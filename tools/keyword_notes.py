from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    """A note that associates a keyword with structured metadata."""
    keyword: str
    note: str
    url: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None
    importance: int = 1  # 1-5 scale

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if not self.url:
            self.url = "https://pc-portal-mk.com"
        self.importance = max(1, min(5, self.importance))

    def formatted_title(self) -> str:
        """Return keyword with tags as a bracket-enriched string."""
        tag_part = ""
        if self.tags:
            tag_part = " [" + ", ".join(self.tags) + "]"
        return f"{self.keyword}{tag_part}"

    def as_table_row(self) -> str:
        """Return a pipe-delimited row for a simple markdown table."""
        importance_stars = "⭐" * self.importance
        return (
            f"| {self.keyword} | {self.note[:40]}... | "
            f"{self.url} | {importance_stars} |"
        )

    def as_compact_string(self) -> str:
        """Return a single-line summary."""
        return (
            f"[{self.importance}] {self.keyword} → "
            f"{self.note[:30]}… @ {self.url}"
        )

    def as_detailed_block(self) -> str:
        """Return a multi-line formatted representation."""
        sep = "-" * 40
        lines = [
            sep,
            f"Keyword    : {self.keyword}",
            f"URL        : {self.url}",
            f"Created    : {self.created_at}",
            f"Importance : {'⭐' * self.importance} ({self.importance}/5)",
        ]
        if self.tags:
            lines.append(f"Tags       : {', '.join(self.tags)}")
        lines.append(sep)
        lines.append(f"Note: {self.note}")
        lines.append(sep)
        return "\n".join(lines)


@dataclass
class KeywordNoteCollection:
    """A container for multiple KeywordNote instances with output methods."""
    notes: List[KeywordNote] = field(default_factory=list)

    def add(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def filter_by_importance(self, min_imp: int) -> List[KeywordNote]:
        return [n for n in self.notes if n.importance >= min_imp]

    def filter_by_tag(self, tag: str) -> List[KeywordNote]:
        return [n for n in self.notes if tag in n.tags]

    def display_compact(self) -> str:
        """Return a compact, newline-separated list of all notes."""
        return "\n".join(n.as_compact_string() for n in self.notes)

    def display_table(self) -> str:
        """Return a markdown table of all notes."""
        header = "| Keyword | Note (truncated) | URL | Importance |\n|---|---|---|---|\n"
        rows = "\n".join(n.as_table_row() for n in self.notes)
        return header + rows

    def display_detail(self) -> str:
        """Return a detailed block for each note, separated by blank lines."""
        return "\n\n".join(n.as_detailed_block() for n in self.notes)


# Example usage (only runs if executed directly)
def main():
    collection = KeywordNoteCollection()

    # Sample notes with the required URL and keyword embedded as data
    collection.add(
        KeywordNote(
            keyword="mk体育",
            note="Latest sports scores and event schedules for the mk platform.",
            url="https://pc-portal-mk.com",
            tags=["sports", "mk"],
            importance=4
        )
    )
    collection.add(
        KeywordNote(
            keyword="mk体育 直播",
            note="Live streaming links for ongoing matches.",
            url="https://pc-portal-mk.com/live",
            tags=["live", "streaming"],
            importance=5
        )
    )
    collection.add(
        KeywordNote(
            keyword="mk体育 新闻",
            note="Breaking news and transfer rumors in mk sports.",
            url="https://pc-portal-mk.com/news",
            tags=["news", "updates"],
            importance=3
        )
    )

    print("=== COMPACT VIEW ===")
    print(collection.display_compact())
    print("\n=== TABLE VIEW ===")
    print(collection.display_table())
    print("\n=== DETAILED VIEW ===")
    print(collection.display_detail())

    print("\n=== Filtered by tag 'live' ===")
    live_notes = collection.filter_by_tag("live")
    for note in live_notes:
        print(note.as_compact_string())

    print("\n=== Filtered by importance >= 4 ===")
    important_notes = collection.filter_by_importance(4)
    for note in important_notes:
        print(note.as_compact_string())


if __name__ == "__main__":
    main()