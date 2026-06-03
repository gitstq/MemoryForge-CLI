"""
TUI Dashboard - Terminal User Interface for memory management.
Provides an interactive dashboard for browsing, searching, and managing memories.
"""

import os
import time
import sys
from typing import Optional, List, Dict, Any


class Colors:
    """Terminal color codes."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BG_BLUE = "\033[44m"
    BG_GREEN = "\033[42m"
    BG_RED = "\033[41m"


def _supports_color() -> bool:
    """Check if terminal supports color output."""
    if os.environ.get("NO_COLOR"):
        return False
    if not hasattr(sys.stdout, "isatty") or not sys.stdout.isatty():
        return os.environ.get("FORCE_COLOR", "").lower() in ("1", "true", "yes")
    return True


USE_COLOR = _supports_color()


def c(text: str, color: str) -> str:
    """Apply color to text if supported."""
    if USE_COLOR:
        return f"{color}{text}{Colors.RESET}"
    return text


def bold(text: str) -> str:
    return c(text, Colors.BOLD)


def dim(text: str) -> str:
    return c(text, Colors.DIM)


def green(text: str) -> str:
    return c(text, Colors.GREEN)


def yellow(text: str) -> str:
    return c(text, Colors.YELLOW)


def blue(text: str) -> str:
    return c(text, Colors.BLUE)


def cyan(text: str) -> str:
    return c(text, Colors.CYAN)


def magenta(text: str) -> str:
    return c(text, Colors.MAGENTA)


def red(text: str) -> str:
    return c(text, Colors.RED)


def _truncate(text: str, max_len: int = 60) -> str:
    """Truncate text with ellipsis."""
    if len(text) <= max_len:
        return text
    return text[: max_len - 3] + "..."


def _format_size(size_bytes: int) -> str:
    """Format bytes to human-readable size."""
    for unit in ("B", "KB", "MB", "GB"):
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"


def _importance_bar(value: float, width: int = 10) -> str:
    """Create a visual importance bar."""
    filled = int(value * width)
    empty = width - filled
    if value >= 0.8:
        bar_color = Colors.GREEN
    elif value >= 0.5:
        bar_color = Colors.YELLOW
    else:
        bar_color = Colors.RED
    bar = c("█" * filled, bar_color) + c("░" * empty, Colors.DIM)
    return bar


class TUIDashboard:
    """Interactive TUI dashboard for MemoryForge."""

    def __init__(self, store):
        self.store = store
        try:
            self._width = min(os.get_terminal_size().columns, 100)
        except (OSError, ValueError):
            self._width = 80

    def _separator(self, char: str = "─") -> str:
        return char * self._width

    def _header(self, title: str) -> str:
        line = self._separator("═")
        return f"\n{c(line, Colors.CYAN)}\n{bold(cyan(f'  🧠 {title}'))}\n{c(line, Colors.CYAN)}"

    def show_banner(self) -> None:
        """Display the MemoryForge welcome banner."""
        banner = f"""
{cyan(bold('  ╔══════════════════════════════════════════════════════╗'))}
{cyan(bold('  ║'))}  {bold(green('🧠 MemoryForge-CLI'))}  {dim('v1.0.0')}                      {cyan(bold('║'))}
{cyan(bold('  ║'))}  {yellow('Lightweight AI Memory Forging Engine')}            {cyan(bold('║'))}
{cyan(bold('  ║'))}  {dim('Zero Dependencies | SQLite | Semantic Search')}      {cyan(bold('║'))}
{cyan(bold('  ╚══════════════════════════════════════════════════════╝'))}
"""
        print(banner)

    def show_stats(self) -> None:
        """Display memory store statistics."""
        stats = self.store.get_stats()
        print(self._header("Memory Store Statistics"))
        print(f"""
  {bold('📊 Overview')}
  {cyan('  Total Memories:')}   {bold(str(stats['total']))}
  {cyan('  Active Memories:')}  {green(str(stats['active']))}
  {cyan('  Expired Memories:')} {red(str(stats['expired']))}
  {cyan('  DB Size:')}          {bold(_format_size(stats['db_size_bytes']))}
  {cyan('  Avg Importance:')}   {_importance_bar(stats['avg_importance'])} {bold(str(stats['avg_importance']))}
  {cyan('  Total Access:')}     {bold(str(stats['total_access']))}
""")

        if stats["categories"]:
            print(f"  {bold('📂 Categories')}")
            for cat in stats["categories"][:8]:
                bar_len = min(cat["count"] * 2, 30)
                bar = c("█" * bar_len, Colors.BLUE)
                print(f"    {cyan(cat['name']):<20} {bar} {bold(str(cat['count']))}")
            print()

        if stats["top_tags"]:
            print(f"  {bold('🏷️  Top Tags')}")
            tag_str = ", ".join(
                f"{blue(t['tag'])}({bold(str(t['count']))})" for t in stats["top_tags"][:10]
            )
            print(f"    {tag_str}\n")

    def show_memories(self, memories: List[Dict[str, Any]], show_score: bool = False) -> None:
        """Display a list of memories in a formatted table."""
        if not memories:
            print(f"\n  {yellow('⚠️  No memories found.')}\n")
            return

        print(self._header(f"Memories ({len(memories)} results)"))
        for i, m in enumerate(memories):
            score_val = m.get("_score", 0)
            score_str = f" {cyan(f'[{score_val:.2f}]')}" if show_score else ""
            print(f"  {bold(cyan(f'#{i + 1}'))}{score_str} {bold(magenta(m['key']))}")
            print(f"     {dim('Category:')} {yellow(m['category'])}  {dim('│')}  {dim('Importance:')} {_importance_bar(m['importance'])} {m['importance']:.1f}  {dim('│')}  {dim('Access:')} {m['access_count']}")
            content_preview = _truncate(m["content"], self._width - 10)
            print(f"     {dim('Content:')} {content_preview}")
            if m.get("tags"):
                tags_str = " ".join(f"{blue('#{t}')}" for t in m["tags"])
                print(f"     {dim('Tags:')} {tags_str}")
            print(f"     {dim('Updated:')} {time.ctime(m['updated_at'])}")
            if i < len(memories) - 1:
                print(f"  {dim(self._separator('─'))}")
        print()

    def show_memory_detail(self, memory: Dict[str, Any]) -> None:
        """Display detailed view of a single memory."""
        print(self._header(f"Memory Detail: {memory['key']}"))
        print(f"""
  {bold('🔑 Key:')}          {magenta(memory['key'])}
  {bold('📂 Category:')}     {yellow(memory['category'])}
  {bold('⭐ Importance:')}   {_importance_bar(memory['importance'])} {memory['importance']:.2f}
  {bold('👁️  Access Count:')} {bold(str(memory['access_count']))}
  {bold('📅 Created:')}      {time.ctime(memory['created_at'])}
  {bold('🔄 Updated:')}      {time.ctime(memory['updated_at'])}
""")
        if memory.get("expires_at"):
            if memory["expires_at"] > time.time():
                remaining = memory["expires_at"] - time.time()
                print(f"  {bold('⏳ Expires In:')}   {green(f'{remaining / 3600:.1f} hours')}")
            else:
                print(f"  {bold('⏰ Status:')}       {red('EXPIRED')}")

        if memory.get("tags"):
            tags_str = " ".join(f"{blue('#{t}')}" for t in memory["tags"])
            print(f"  {bold('🏷️  Tags:')}        {tags_str}")

        print(f"\n  {bold('📝 Content:')}")
        for line in memory["content"].split("\n"):
            print(f"    {line}")
        print()

    def show_categories(self) -> None:
        """Display all memory categories."""
        stats = self.store.get_stats()
        print(self._header("Memory Categories"))
        if not stats["categories"]:
            print(f"  {yellow('⚠️  No categories found.')}\n")
            return
        for cat in stats["categories"]:
            print(f"  {cyan('📂')} {bold(cat['name']):<25} {green(str(cat['count']))} memories")
        print()

    def show_export_summary(self, count: int, format: str) -> None:
        """Display export operation summary."""
        print(self._header("Export Summary"))
        print(f"  {green('✅')} Exported {bold(str(count))} memories in {bold(format.upper())} format\n")

    def show_import_summary(self, count: int) -> None:
        """Display import operation summary."""
        print(self._header("Import Summary"))
        print(f"  {green('✅')} Imported {bold(str(count))} memories\n")

    def show_cleanup_summary(self, expired_count: int, decayed_count: int) -> None:
        """Display cleanup operation summary."""
        print(self._header("Cleanup Summary"))
        print(f"  {green('✅')} Removed {bold(str(expired_count))} expired memories")
        print(f"  {green('✅')} Decayed importance for {bold(str(decayed_count))} old memories\n")
