"""
MemoryForge CLI - Command-line interface for the AI Memory Forging Engine.
"""

import argparse
import json
import sys
import os

from .memory_store import MemoryStore
from .semantic_search import SemanticSearchEngine
from .tui_dashboard import TUIDashboard


def create_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="memoryforge",
        description="🧠 MemoryForge-CLI - Lightweight Terminal AI Memory Forging Engine",
        epilog="Examples:\n"
               "  memoryforge store --key user_pref --content 'User prefers dark mode' --category preference\n"
               "  memoryforge search 'dark mode'\n"
               "  memoryforge list --category preference\n"
               "  memoryforge dashboard\n"
               "  memoryforge export --format json -o memories.json",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument("--version", action="version", version="MemoryForge-CLI v1.0.0")
    parser.add_argument("--db", default="~/.memoryforge/memory.db", help="Custom database path")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # store command
    store_p = subparsers.add_parser("store", help="Store a new memory")
    store_p.add_argument("--key", "-k", required=True, help="Unique memory key")
    store_p.add_argument("--content", "-c", required=True, help="Memory content")
    store_p.add_argument("--category", "-g", default="general", help="Memory category")
    store_p.add_argument("--tags", "-t", nargs="+", default=[], help="Memory tags")
    store_p.add_argument("--importance", "-i", type=float, default=0.5, help="Importance (0.0-1.0)")
    store_p.add_argument("--ttl", type=int, default=None, help="Time-to-live in seconds")
    store_p.add_argument("--json", dest="meta_json", help="JSON metadata string")

    # get command
    get_p = subparsers.add_parser("get", help="Retrieve a memory by key")
    get_p.add_argument("--key", "-k", required=True, help="Memory key to retrieve")
    get_p.add_argument("--json", dest="as_json", action="store_true", help="Output as JSON")

    # update command
    update_p = subparsers.add_parser("update", help="Update an existing memory")
    update_p.add_argument("--key", "-k", required=True, help="Memory key to update")
    update_p.add_argument("--content", "-c", help="New content")
    update_p.add_argument("--category", "-g", help="New category")
    update_p.add_argument("--tags", "-t", nargs="+", help="New tags")
    update_p.add_argument("--importance", "-i", type=float, help="New importance")
    update_p.add_argument("--ttl", type=int, help="New TTL in seconds")

    # delete command
    delete_p = subparsers.add_parser("delete", help="Delete a memory")
    delete_p.add_argument("--key", "-k", required=True, help="Memory key to delete")

    # search command
    search_p = subparsers.add_parser("search", help="Search memories with semantic scoring")
    search_p.add_argument("query", help="Search query")
    search_p.add_argument("--category", "-g", help="Filter by category")
    search_p.add_argument("--tags", "-t", nargs="+", help="Filter by tags")
    search_p.add_argument("--limit", "-l", type=int, default=20, help="Max results")
    search_p.add_argument("--min-importance", type=float, default=0.0, help="Min importance threshold")
    search_p.add_argument("--json", dest="as_json", action="store_true", help="Output as JSON")

    # list command
    list_p = subparsers.add_parser("list", help="List all memories")
    list_p.add_argument("--category", "-g", help="Filter by category")
    list_p.add_argument("--limit", "-l", type=int, default=50, help="Max results")
    list_p.add_argument("--offset", type=int, default=0, help="Offset for pagination")
    list_p.add_argument("--sort", choices=["updated_at", "created_at", "importance", "access_count", "key"], default="updated_at")
    list_p.add_argument("--asc", action="store_true", help="Sort ascending")
    list_p.add_argument("--json", dest="as_json", action="store_true", help="Output as JSON")

    # stats command
    subparsers.add_parser("stats", help="Show memory store statistics")

    # dashboard command
    subparsers.add_parser("dashboard", help="Show interactive TUI dashboard")

    # categories command
    subparsers.add_parser("categories", help="List all memory categories")

    # export command
    export_p = subparsers.add_parser("export", help="Export memories")
    export_p.add_argument("--format", "-f", choices=["json", "markdown", "csv"], default="json")
    export_p.add_argument("--output", "-o", help="Output file path (default: stdout)")

    # import command
    import_p = subparsers.add_parser("import", help="Import memories from file")
    import_p.add_argument("--file", "-f", required=True, help="Input file path")
    import_p.add_argument("--format", choices=["json"], default="json")
    import_p.add_argument("--overwrite", action="store_true", help="Overwrite existing memories")

    # cleanup command
    cleanup_p = subparsers.add_parser("cleanup", help="Cleanup expired and decay old memories")
    cleanup_p.add_argument("--decay-factor", type=float, default=0.95, help="Decay factor (0-1)")
    cleanup_p.add_argument("--decay-days", type=int, default=30, help="Days threshold for decay")

    return parser


def main(argv: list = None) -> int:
    """Main CLI entry point."""
    parser = create_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    store = MemoryStore(db_path=args.db)
    engine = SemanticSearchEngine()
    tui = TUIDashboard(store)

    try:
        if args.command == "store":
            metadata = None
            if hasattr(args, "meta_json") and args.meta_json:
                metadata = json.loads(args.meta_json)
            result = store.store(
                key=args.key,
                content=args.content,
                category=args.category,
                tags=args.tags,
                importance=args.importance,
                ttl_seconds=args.ttl,
                metadata=metadata,
            )
            print(json.dumps(result, ensure_ascii=False, indent=2))

        elif args.command == "get":
            result = store.get_by_key(args.key)
            if result:
                if args.as_json:
                    print(json.dumps(result, ensure_ascii=False, indent=2))
                else:
                    tui.show_memory_detail(result)
            else:
                print(f"❌ Memory not found: {args.key}", file=sys.stderr)
                return 1

        elif args.command == "update":
            result = store.update(
                key=args.key,
                content=args.content,
                category=args.category,
                tags=args.tags,
                importance=args.importance,
                ttl_seconds=args.ttl,
            )
            if result:
                print(json.dumps(result, ensure_ascii=False, indent=2))
            else:
                print(f"❌ Memory not found: {args.key}", file=sys.stderr)
                return 1

        elif args.command == "delete":
            if store.delete(args.key):
                print(f"✅ Memory deleted: {args.key}")
            else:
                print(f"❌ Memory not found: {args.key}", file=sys.stderr)
                return 1

        elif args.command == "search":
            memories = store.search(
                query=args.query,
                category=args.category,
                tags=args.tags,
                limit=args.limit,
                importance_threshold=args.min_importance,
            )
            results = engine.search(args.query, memories, limit=args.limit)
            if args.as_json:
                print(json.dumps(results, ensure_ascii=False, indent=2))
            else:
                tui.show_memories(results, show_score=True)

        elif args.command == "list":
            memories = store.list_all(
                category=args.category,
                limit=args.limit,
                offset=args.offset,
                sort_by=args.sort,
                ascending=args.asc,
            )
            if args.as_json:
                print(json.dumps(memories, ensure_ascii=False, indent=2))
            else:
                tui.show_memories(memories)

        elif args.command == "stats":
            tui.show_stats()

        elif args.command == "dashboard":
            tui.show_banner()
            tui.show_stats()
            recent = store.list_all(limit=10, sort_by="updated_at")
            tui.show_memories(recent)

        elif args.command == "categories":
            tui.show_categories()

        elif args.command == "export":
            data = store.export_memories(format=args.format)
            if args.output:
                os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
                with open(args.output, "w", encoding="utf-8") as f:
                    f.write(data)
                tui.show_export_summary(len(store.list_all(limit=10000)), args.format)
                print(f"  📁 Saved to: {args.output}\n")
            else:
                print(data)

        elif args.command == "import":
            with open(args.file, "r", encoding="utf-8") as f:
                data = f.read()
            count = store.import_memories(data, format=args.format, overwrite=args.overwrite)
            tui.show_import_summary(count)

        elif args.command == "cleanup":
            expired = store.cleanup_expired()
            decayed = store.decay_importance(factor=args.decay_factor, days_threshold=args.decay_days)
            tui.show_cleanup_summary(expired, decayed)

    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        return 1
    finally:
        store.close()

    return 0


if __name__ == "__main__":
    sys.exit(main())
