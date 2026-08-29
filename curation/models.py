from dataclasses import dataclass


@dataclass
class Article:
    id: str
    title: str
    published_date: str
    snippet: str
    source_name: str
    source_url: str


@dataclass
class CuratedItem:
    article: Article
    relevance_score: int
    category: str
    one_line_summary: str
    why_it_matters: str
    suggested_action: str
