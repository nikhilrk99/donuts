import json
import time

from groq import RateLimitError

from .models import Article, CuratedItem

DEFAULT_MODEL = "openai/gpt-oss-120b"

TREEHOUSE_CONTEXT = """You are an industry analyst for Treehouse, a company focused on residential \
electrification: helping homeowners adopt EV chargers and home battery storage. Treehouse cares about \
signals that affect their product roadmap, installer operations, pricing/incentives, competitive position, \
and regulatory environment. Specifically, they care about:
- Utility and government incentives, rebates, and tax credits for home batteries and EV chargers
- Interconnection, permitting, and building code rules that affect install speed and cost
- Utility rate design (time-of-use, net metering, demand response, VPP programs) that affects the ROI \
homeowners get from batteries and smart charging
- Battery and charger hardware cost/technology trends
- Competitor product launches, pricing moves, and funding rounds in home electrification
- Installer labor, supply chain, and operational constraints
- Broader EV and grid trends only insofar as they affect residential adoption

Articles about utility-scale generation, offshore wind, commercial/fleet EVs, or data center power demand \
are LOW relevance to Treehouse unless they directly affect residential electrification.

For each article, respond with a JSON object with exactly these fields:
- "relevance_score": integer 0-10, how relevant/important this is for Treehouse to know about right now
- "category": one of "incentives_financing", "regulatory_policy", "utility_rates_programs", \
"technology_hardware", "competitive_market", "operations_labor", "low_relevance"
- "one_line_summary": a single sentence summarizing the article
- "why_it_matters": 1-2 sentences on why this specifically matters to Treehouse's business
- "suggested_action": 1 concrete, specific action Treehouse could take in response (or "Monitor only" \
if no action is warranted)

Respond with ONLY the JSON object, no other text."""


def score_article(client, article: Article, model: str = DEFAULT_MODEL) -> CuratedItem:
    user_prompt = (
        f"Source: {article.source_name}\n"
        f"Published: {article.published_date}\n"
        f"Title: {article.title}\n"
        f"Content: {article.snippet}"
    )

    max_attempts = 5
    for attempt in range(max_attempts):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": TREEHOUSE_CONTEXT},
                    {"role": "user", "content": user_prompt},
                ],
                response_format={"type": "json_object"},
                temperature=0.2,
            )
            break
        except RateLimitError:
            if attempt == max_attempts - 1:
                raise
            time.sleep(2 * (attempt + 1))

    data = json.loads(response.choices[0].message.content)

    return CuratedItem(
        article=article,
        relevance_score=int(data["relevance_score"]),
        category=data["category"],
        one_line_summary=data["one_line_summary"],
        why_it_matters=data["why_it_matters"],
        suggested_action=data["suggested_action"],
    )
