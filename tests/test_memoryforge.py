"""
Unit tests for MemoryForge-CLI.
"""

import os
import sys
import json
import tempfile
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.memory_store import MemoryStore
from src.semantic_search import SemanticSearchEngine


class TestMemoryStore(unittest.TestCase):
    """Test cases for MemoryStore."""

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.tmpdir, "test.db")
        self.store = MemoryStore(db_path=self.db_path)

    def tearDown(self):
        self.store.close()
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        os.rmdir(self.tmpdir)

    def test_store_and_retrieve(self):
        """Test basic store and retrieve operations."""
        result = self.store.store(
            key="test_key",
            content="Test content",
            category="test",
            tags=["unit", "test"],
            importance=0.8,
        )
        self.assertIsNotNone(result)
        self.assertEqual(result["key"], "test_key")
        self.assertEqual(result["content"], "Test content")
        self.assertEqual(result["category"], "test")
        self.assertEqual(result["tags"], ["unit", "test"])
        self.assertEqual(result["importance"], 0.8)

    def test_get_by_key(self):
        """Test retrieval by key."""
        self.store.store(key="get_test", content="Get test content")
        result = self.store.get_by_key("get_test")
        self.assertIsNotNone(result)
        self.assertEqual(result["content"], "Get test content")
        self.assertEqual(result["access_count"], 1)

    def test_update(self):
        """Test memory update."""
        self.store.store(key="update_test", content="Original content")
        result = self.store.update(key="update_test", content="Updated content", importance=0.9)
        self.assertIsNotNone(result)
        self.assertEqual(result["content"], "Updated content")
        self.assertEqual(result["importance"], 0.9)

    def test_delete(self):
        """Test memory deletion."""
        self.store.store(key="delete_test", content="To be deleted")
        self.assertTrue(self.store.delete("delete_test"))
        self.assertIsNone(self.store.get_by_key("delete_test"))
        self.assertFalse(self.store.delete("delete_test"))

    def test_search(self):
        """Test memory search."""
        self.store.store(key="python_tip", content="Use list comprehension in Python", category="coding", tags=["python"])
        self.store.store(key="rust_tip", content="Use ownership model in Rust", category="coding", tags=["rust"])
        self.store.store(key="recipe", content="Cook pasta with olive oil", category="cooking", tags=["food"])

        results = self.store.search("python")
        self.assertTrue(len(results) >= 1)
        self.assertTrue(any(r["key"] == "python_tip" for r in results))

        results = self.store.search("pasta", category="cooking")
        self.assertTrue(len(results) >= 1)

    def test_ttl_expiration(self):
        """Test TTL-based expiration."""
        self.store.store(key="ttl_test", content="Expires soon", ttl_seconds=1)
        result = self.store.get_by_key("ttl_test")
        self.assertIsNotNone(result)

        time.sleep(1.1)
        results = self.store.search("ttl_test")
        self.assertEqual(len(results), 0)

    def test_importance_bounds(self):
        """Test importance value clamping."""
        result = self.store.store(key="bounds_test", content="Test", importance=1.5)
        self.assertLessEqual(result["importance"], 1.0)

        result = self.store.store(key="bounds_test2", content="Test", importance=-0.5)
        self.assertGreaterEqual(result["importance"], 0.0)

    def test_stats(self):
        """Test statistics generation."""
        self.store.store(key="s1", content="Content 1", category="cat_a")
        self.store.store(key="s2", content="Content 2", category="cat_a")
        self.store.store(key="s3", content="Content 3", category="cat_b")

        stats = self.store.get_stats()
        self.assertEqual(stats["total"], 3)
        self.assertEqual(stats["active"], 3)
        self.assertEqual(stats["expired"], 0)

    def test_export_import_json(self):
        """Test JSON export and import roundtrip."""
        self.store.store(key="exp1", content="Export content 1", tags=["export"])
        self.store.store(key="exp2", content="Export content 2", tags=["export"])

        exported = self.store.export_memories(format="json")
        imported_data = json.loads(exported)
        self.assertEqual(len(imported_data), 2)

    def test_export_markdown(self):
        """Test Markdown export."""
        self.store.store(key="md_test", content="Markdown content", category="docs")
        md = self.store.export_memories(format="markdown")
        self.assertIn("md_test", md)
        self.assertIn("Markdown content", md)

    def test_export_csv(self):
        """Test CSV export."""
        self.store.store(key="csv_test", content="CSV content")
        csv = self.store.export_memories(format="csv")
        self.assertIn("csv_test", csv)
        self.assertIn("key,content", csv)

    def test_cleanup_expired(self):
        """Test expired memory cleanup."""
        self.store.store(key="expire_soon", content="Will expire", ttl_seconds=0)
        time.sleep(0.5)
        count = self.store.cleanup_expired()
        self.assertGreaterEqual(count, 1)

    def test_decay_importance(self):
        """Test importance decay."""
        self.store.store(key="old_memory", content="Old content", importance=0.9)
        count = self.store.decay_importance(factor=0.5, days_threshold=0)
        self.assertGreaterEqual(count, 1)

    def test_list_pagination(self):
        """Test list with pagination."""
        for i in range(5):
            self.store.store(key=f"page_{i}", content=f"Content {i}")

        page1 = self.store.list_all(limit=2, offset=0)
        page2 = self.store.list_all(limit=2, offset=2)
        self.assertEqual(len(page1), 2)
        self.assertEqual(len(page2), 2)
        self.assertNotEqual(page1[0]["key"], page2[0]["key"])

    def test_overwrite_store(self):
        """Test that storing with same key overwrites."""
        self.store.store(key="overwrite", content="V1")
        result = self.store.store(key="overwrite", content="V2")
        self.assertEqual(result["content"], "V2")


class TestSemanticSearch(unittest.TestCase):
    """Test cases for SemanticSearchEngine."""

    def setUp(self):
        self.engine = SemanticSearchEngine()

    def test_basic_search(self):
        """Test basic search functionality."""
        memories = [
            {"key": "m1", "content": "Python programming language tutorial", "category": "coding", "tags": ["python"], "importance": 0.5, "updated_at": time.time(), "access_count": 0},
            {"key": "m2", "content": "JavaScript web development guide", "category": "coding", "tags": ["javascript"], "importance": 0.5, "updated_at": time.time(), "access_count": 0},
            {"key": "m3", "content": "Cooking Italian pasta recipes", "category": "food", "tags": ["cooking"], "importance": 0.5, "updated_at": time.time(), "access_count": 0},
        ]
        results = self.engine.search("python programming", memories)
        self.assertTrue(len(results) > 0)
        self.assertEqual(results[0]["key"], "m1")

    def test_empty_query(self):
        """Test empty query returns empty results."""
        results = self.engine.search("", [{"key": "m1", "content": "test"}])
        self.assertEqual(len(results), 0)

    def test_importance_boost(self):
        """Test that higher importance memories get a boost."""
        memories = [
            {"key": "low", "content": "Python tips", "category": "coding", "tags": [], "importance": 0.1, "updated_at": time.time(), "access_count": 0},
            {"key": "high", "content": "Python tips", "category": "coding", "tags": [], "importance": 1.0, "updated_at": time.time(), "access_count": 0},
        ]
        results = self.engine.search("python", memories)
        self.assertTrue(len(results) >= 2)
        high_score = next(r["_score"] for r in results if r["key"] == "high")
        low_score = next(r["_score"] for r in results if r["key"] == "low")
        self.assertGreater(high_score, low_score)

    def test_tag_search(self):
        """Test search matches against tags."""
        memories = [
            {"key": "m1", "content": "Generic content", "category": "general", "tags": ["python", "ml"], "importance": 0.5, "updated_at": time.time(), "access_count": 0},
        ]
        results = self.engine.search("python ml", memories)
        self.assertTrue(len(results) > 0)


if __name__ == "__main__":
    unittest.main()
