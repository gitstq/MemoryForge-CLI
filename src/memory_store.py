"""
Memory Store - Core storage engine for memory management.
Provides SQLite-backed persistent storage with full CRUD operations.
"""

import sqlite3
import json
import time
import os
from typing import Optional, List, Dict, Any


class MemoryStore:
    """Core memory storage engine using SQLite."""

    def __init__(self, db_path: str = "~/.memoryforge/memory.db"):
        self.db_path = os.path.expanduser(db_path)
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self._conn: Optional[sqlite3.Connection] = None
        self._init_db()

    def _get_conn(self) -> sqlite3.Connection:
        if self._conn is None:
            self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA journal_mode=WAL")
            self._conn.execute("PRAGMA foreign_keys=ON")
        return self._conn

    def _init_db(self) -> None:
        conn = self._get_conn()
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                category TEXT DEFAULT 'general',
                tags TEXT DEFAULT '[]',
                importance REAL DEFAULT 0.5,
                access_count INTEGER DEFAULT 0,
                created_at REAL NOT NULL,
                updated_at REAL NOT NULL,
                expires_at REAL,
                metadata TEXT DEFAULT '{}'
            );
            CREATE TABLE IF NOT EXISTS memory_tags (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                memory_id INTEGER NOT NULL,
                tag TEXT NOT NULL,
                FOREIGN KEY (memory_id) REFERENCES memories(id) ON DELETE CASCADE
            );
            CREATE INDEX IF NOT EXISTS idx_memories_key ON memories(key);
            CREATE INDEX IF NOT EXISTS idx_memories_category ON memories(category);
            CREATE INDEX IF NOT EXISTS idx_memories_importance ON memories(importance);
            CREATE INDEX IF NOT EXISTS idx_memories_created ON memories(created_at);
            CREATE INDEX IF NOT EXISTS idx_tags_tag ON memory_tags(tag);
            CREATE INDEX IF NOT EXISTS idx_tags_memory ON memory_tags(memory_id);
        """)
        conn.commit()

    def store(
        self,
        key: str,
        content: str,
        category: str = "general",
        tags: Optional[List[str]] = None,
        importance: float = 0.5,
        ttl_seconds: Optional[int] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Store a new memory entry."""
        conn = self._get_conn()
        now = time.time()
        importance = max(0.0, min(1.0, importance))
        expires_at = now + ttl_seconds if ttl_seconds is not None else None
        tags_json = json.dumps(tags or [], ensure_ascii=False)
        meta_json = json.dumps(metadata or {}, ensure_ascii=False)

        try:
            cursor = conn.execute(
                """INSERT INTO memories (key, content, category, tags, importance, created_at, updated_at, expires_at, metadata)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (key, content, category, tags_json, importance, now, now, expires_at, meta_json),
            )
            memory_id = cursor.lastrowid

            for tag in (tags or []):
                conn.execute(
                    "INSERT INTO memory_tags (memory_id, tag) VALUES (?, ?)",
                    (memory_id, tag),
                )

            conn.commit()
            return self.get(memory_id)

        except sqlite3.IntegrityError:
            return self.update(key, content, category, tags, importance, metadata, ttl_seconds)

    def get(self, memory_id: int) -> Optional[Dict[str, Any]]:
        """Retrieve a memory by ID."""
        conn = self._get_conn()
        row = conn.execute("SELECT * FROM memories WHERE id = ?", (memory_id,)).fetchone()
        if row:
            result = dict(row)
            result["tags"] = json.loads(result["tags"])
            result["metadata"] = json.loads(result["metadata"])
            conn.execute(
                "UPDATE memories SET access_count = access_count + 1, updated_at = ? WHERE id = ?",
                (time.time(), memory_id),
            )
            conn.commit()
            return result
        return None

    def get_by_key(self, key: str) -> Optional[Dict[str, Any]]:
        """Retrieve a memory by its key."""
        conn = self._get_conn()
        row = conn.execute("SELECT * FROM memories WHERE key = ?", (key,)).fetchone()
        if row:
            result = dict(row)
            result["tags"] = json.loads(result["tags"])
            result["metadata"] = json.loads(result["metadata"])
            conn.execute(
                "UPDATE memories SET access_count = access_count + 1, updated_at = ? WHERE id = ?",
                (time.time(), result["id"]),
            )
            conn.commit()
            return result
        return None

    def update(
        self,
        key: str,
        content: Optional[str] = None,
        category: Optional[str] = None,
        tags: Optional[List[str]] = None,
        importance: Optional[float] = None,
        metadata: Optional[Dict[str, Any]] = None,
        ttl_seconds: Optional[int] = None,
    ) -> Optional[Dict[str, Any]]:
        """Update an existing memory entry."""
        conn = self._get_conn()
        row = conn.execute("SELECT * FROM memories WHERE key = ?", (key,)).fetchone()
        if not row:
            return None

        now = time.time()
        updates = {"updated_at": now}
        if content is not None:
            updates["content"] = content
        if category is not None:
            updates["category"] = category
        if tags is not None:
            updates["tags"] = json.dumps(tags, ensure_ascii=False)
        if importance is not None:
            updates["importance"] = max(0.0, min(1.0, importance))
        if metadata is not None:
            updates["metadata"] = json.dumps(metadata, ensure_ascii=False)
        if ttl_seconds is not None:
            updates["expires_at"] = now + ttl_seconds

        set_clause = ", ".join(f"{k} = ?" for k in updates)
        values = list(updates.values()) + [key]
        conn.execute(f"UPDATE memories SET {set_clause} WHERE key = ?", values)

        if tags is not None:
            memory_id = dict(row)["id"]
            conn.execute("DELETE FROM memory_tags WHERE memory_id = ?", (memory_id,))
            for tag in tags:
                conn.execute(
                    "INSERT INTO memory_tags (memory_id, tag) VALUES (?, ?)",
                    (memory_id, tag),
                )

        conn.commit()
        return self.get_by_key(key)

    def delete(self, key: str) -> bool:
        """Delete a memory by key."""
        conn = self._get_conn()
        row = conn.execute("SELECT id FROM memories WHERE key = ?", (key,)).fetchone()
        if row:
            conn.execute("DELETE FROM memory_tags WHERE memory_id = ?", (row["id"],))
            conn.execute("DELETE FROM memories WHERE key = ?", (key,))
            conn.commit()
            return True
        return False

    def search(
        self,
        query: str,
        category: Optional[str] = None,
        tags: Optional[List[str]] = None,
        limit: int = 20,
        importance_threshold: float = 0.0,
    ) -> List[Dict[str, Any]]:
        """Search memories by keyword with optional filters."""
        conn = self._get_conn()
        now = time.time()
        conditions = ["expires_at IS NULL OR expires_at > ?", "importance >= ?"]
        params: List[Any] = [now, importance_threshold]

        if query:
            conditions.append("(key LIKE ? OR content LIKE ? OR category LIKE ?)")
            q = f"%{query}%"
            params.extend([q, q, q])

        if category:
            conditions.append("category = ?")
            params.append(category)

        if tags:
            placeholders = ",".join("?" * len(tags))
            conditions.append(
                f"id IN (SELECT memory_id FROM memory_tags WHERE tag IN ({placeholders}))"
            )
            params.extend(tags)

        where = " AND ".join(conditions)
        sql = f"SELECT * FROM memories WHERE {where} ORDER BY importance DESC, updated_at DESC LIMIT ?"
        params.append(limit)

        rows = conn.execute(sql, params).fetchall()
        results = []
        for row in rows:
            r = dict(row)
            r["tags"] = json.loads(r["tags"])
            r["metadata"] = json.loads(r["metadata"])
            results.append(r)
        return results

    def list_all(
        self,
        category: Optional[str] = None,
        limit: int = 50,
        offset: int = 0,
        sort_by: str = "updated_at",
        ascending: bool = False,
    ) -> List[Dict[str, Any]]:
        """List all memories with optional filtering and sorting."""
        conn = self._get_conn()
        now = time.time()
        conditions = ["expires_at IS NULL OR expires_at > ?"]
        params: List[Any] = [now]

        if category:
            conditions.append("category = ?")
            params.append(category)

        allowed_sorts = {"updated_at", "created_at", "importance", "access_count", "key"}
        if sort_by not in allowed_sorts:
            sort_by = "updated_at"
        order = "ASC" if ascending else "DESC"

        where = " AND ".join(conditions)
        sql = f"SELECT * FROM memories WHERE {where} ORDER BY {sort_by} {order} LIMIT ? OFFSET ?"
        params.extend([limit, offset])

        rows = conn.execute(sql, params).fetchall()
        results = []
        for row in rows:
            r = dict(row)
            r["tags"] = json.loads(r["tags"])
            r["metadata"] = json.loads(r["metadata"])
            results.append(r)
        return results

    def get_stats(self) -> Dict[str, Any]:
        """Get memory store statistics."""
        conn = self._get_conn()
        now = time.time()

        total = conn.execute("SELECT COUNT(*) FROM memories").fetchone()[0]
        active = conn.execute(
            "SELECT COUNT(*) FROM memories WHERE expires_at IS NULL OR expires_at > ?", (now,)
        ).fetchone()[0]
        expired = total - active

        categories = conn.execute(
            "SELECT category, COUNT(*) as cnt FROM memories WHERE expires_at IS NULL OR expires_at > ? GROUP BY category ORDER BY cnt DESC",
            (now,),
        ).fetchall()

        top_tags = conn.execute(
            "SELECT tag, COUNT(*) as cnt FROM memory_tags GROUP BY tag ORDER BY cnt DESC LIMIT 10",
        ).fetchall()

        avg_importance = conn.execute(
            "SELECT AVG(importance) FROM memories WHERE expires_at IS NULL OR expires_at > ?", (now,)
        ).fetchone()[0]

        total_access = conn.execute("SELECT SUM(access_count) FROM memories").fetchone()[0] or 0

        return {
            "total": total,
            "active": active,
            "expired": expired,
            "categories": [{"name": r["category"], "count": r["cnt"]} for r in categories],
            "top_tags": [{"tag": r["tag"], "count": r["cnt"]} for r in top_tags],
            "avg_importance": round(avg_importance or 0, 3),
            "total_access": total_access,
            "db_size_bytes": os.path.getsize(self.db_path) if os.path.exists(self.db_path) else 0,
        }

    def cleanup_expired(self) -> int:
        """Remove expired memories and return count of deleted entries."""
        conn = self._get_conn()
        now = time.time()
        expired = conn.execute(
            "SELECT id FROM memories WHERE expires_at IS NOT NULL AND expires_at <= ?", (now + 0.1,)
        ).fetchall()

        count = len(expired)
        for row in expired:
            conn.execute("DELETE FROM memory_tags WHERE memory_id = ?", (row["id"],))
            conn.execute("DELETE FROM memories WHERE id = ?", (row["id"],))

        conn.commit()
        return count

    def decay_importance(self, factor: float = 0.95, days_threshold: int = 30) -> int:
        """Apply time-based importance decay to old memories."""
        conn = self._get_conn()
        threshold = time.time() - (days_threshold * 86400)
        cursor = conn.execute(
            "UPDATE memories SET importance = importance * ?, updated_at = ? WHERE created_at < ? AND importance > 0.01",
            (factor, time.time(), threshold),
        )
        conn.commit()
        return cursor.rowcount

    def export_memories(self, format: str = "json") -> str:
        """Export all active memories to specified format."""
        memories = self.list_all(limit=10000)
        if format == "json":
            return json.dumps(memories, ensure_ascii=False, indent=2)
        elif format == "markdown":
            lines = ["# MemoryForge Export\n"]
            for m in memories:
                lines.append(f"## [{m['category']}] {m['key']}")
                lines.append(f"- **Importance**: {m['importance']}")
                lines.append(f"- **Tags**: {', '.join(m['tags']) if m['tags'] else 'None'}")
                lines.append(f"- **Access Count**: {m['access_count']}")
                lines.append(f"- **Created**: {time.ctime(m['created_at'])}")
                lines.append(f"\n{m['content']}\n")
            return "\n".join(lines)
        elif format == "csv":
            lines = ["key,content,category,importance,access_count,tags"]
            for m in memories:
                tags_str = ";".join(m["tags"])
                content_safe = m["content"].replace('"', '""').replace("\n", " ")
                lines.append(f'"{m["key"]}","{content_safe}","{m["category"]}",{m["importance"]},{m["access_count"]},"{tags_str}"')
            return "\n".join(lines)
        else:
            raise ValueError(f"Unsupported export format: {format}")

    def import_memories(self, data: str, format: str = "json", overwrite: bool = False) -> int:
        """Import memories from exported data."""
        if format == "json":
            memories = json.loads(data)
        else:
            raise ValueError(f"Unsupported import format: {format}")

        count = 0
        for m in memories:
            key = m.get("key", f"imported_{count}")
            if not overwrite and self.get_by_key(key):
                continue
            self.store(
                key=key,
                content=m.get("content", ""),
                category=m.get("category", "general"),
                tags=m.get("tags", []),
                importance=m.get("importance", 0.5),
                metadata=m.get("metadata", {}),
            )
            count += 1
        return count

    def close(self) -> None:
        """Close the database connection."""
        if self._conn:
            self._conn.close()
            self._conn = None
