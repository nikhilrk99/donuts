import json
from pathlib import Path

from .models import Article, CuratedItem
from .scorer import score_article

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "sources.json"


def load_articles(path: Path = DATA_PATH) -> list[Article]:
    with open(path) as f:
        sources = json.load(f)

    articles = []
    for source in sources:
        for raw in source["articles"]:
            articles.append(
                Article(
                    id=raw["id"],
                    title=raw["title"],
                    published_date=raw["published_date"],
                    snippet=raw["snippet"],
                    source_name=source["name"],
                    source_url=source["url"],
                )
            )
    return articles


def curate(client, model: str, top_n: int = 10) -> list[CuratedItem]:
    articles = load_articles()
    curated = [score_article(client, article, model=model) for article in articles]
    curated.sort(key=lambda item: item.relevance_score, reverse=True)
    return curated[:top_n]
