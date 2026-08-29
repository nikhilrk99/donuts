import os
import sys
from datetime import date
from pathlib import Path

from dotenv import load_dotenv

from curation.pipeline import curate, load_articles
from digest.generator import generate_digest

TOP_N = 10
DIGESTS_DIR = Path(__file__).resolve().parent / "digests"


def main() -> None:
    load_dotenv()
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print(
            "Error: GROQ_API_KEY is not set.\n"
            "Get a free key at https://console.groq.com/keys, then add it to a .env file "
            "(see .env.example) or export it in your shell.",
            file=sys.stderr,
        )
        sys.exit(1)

    from groq import Groq

    client = Groq(api_key=api_key)

    total_articles = len(load_articles())
    print(f"Scoring {total_articles} articles from 10 sources...")
    curated_items = curate(client, model="openai/gpt-oss-120b", top_n=TOP_N)

    today = date.today().isoformat()
    digest_text = generate_digest(curated_items, date_str=today, total_considered=total_articles)

    DIGESTS_DIR.mkdir(exist_ok=True)
    out_path = DIGESTS_DIR / f"{today}-treehouse-digest.md"
    out_path.write_text(digest_text)

    print(f"Digest written to {out_path}")


if __name__ == "__main__":
    main()
