from collections import defaultdict

from curation.models import CuratedItem

CATEGORY_LABELS = {
    "incentives_financing": "Incentives & Financing",
    "regulatory_policy": "Regulatory & Policy",
    "utility_rates_programs": "Utility Rates & Programs",
    "technology_hardware": "Technology & Hardware",
    "competitive_market": "Competitive & Market",
    "operations_labor": "Operations & Labor",
    "low_relevance": "Other",
}


def generate_digest(items: list[CuratedItem], date_str: str, total_considered: int) -> str:
    by_category: dict[str, list[CuratedItem]] = defaultdict(list)
    for item in items:
        by_category[item.category].append(item)

    # Order categories by their highest-scoring item, descending.
    ordered_categories = sorted(
        by_category.keys(),
        key=lambda cat: max(i.relevance_score for i in by_category[cat]),
        reverse=True,
    )

    lines = [
        f"# Treehouse Industry Digest — {date_str}",
        "",
        f"_Top {len(items)} of {total_considered} updates across 10 sources, ranked by relevance to "
        f"Treehouse's residential electrification business._",
        "",
    ]

    for category in ordered_categories:
        label = CATEGORY_LABELS.get(category, category.replace("_", " ").title())
        lines.append(f"## {label}")
        lines.append("")
        for item in by_category[category]:
            lines.append(f"### {item.article.title} ({item.relevance_score}/10)")
            lines.append(f"**Source:** {item.article.source_name} · {item.article.published_date}")
            lines.append("")
            lines.append(item.one_line_summary)
            lines.append("")
            lines.append(f"**Why it matters:** {item.why_it_matters}")
            lines.append("")
            lines.append(f"**Suggested action:** {item.suggested_action}")
            lines.append("")
            lines.append("---")
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"
