"""
Tier existing auto-published articles: mark short, unprotected auto articles as noindex.
They stay live on the site and homepage; they are only removed from the Google index/sitemap.

Default is a dry run. Nothing changes unless --apply is passed.
"""

import argparse
import os
import sys
from datetime import datetime, timedelta, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from backend.database import SessionLocal
from backend.models import Article

# Slugs (or slug prefixes) that already earn impressions or clicks in Search Console. Never touch these.
PROTECTED_PREFIXES = (
    "2027-is-coming-ten-things-the-economist",
    "apple-reportedly-developing-ai-agent-for-mac",
    "gta-6-map-exploration-reveals-unusual-cow",
    "is-club-kid-a-conservative-movie",
)


def load_protected_file() -> set:
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "protected_slugs.txt")
    try:
        with open(path, encoding="utf-8") as fh:
            return {ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")}
    except FileNotFoundError:
        print(f"[warn] {path} not found: only manual articles and the built-in list are protected")
        return set()


def word_count(text: str) -> int:
    return len((text or "").split())


def manual_slugs() -> set:
    try:
        from backend.scripts.publish_manual import MANUAL_ARTICLES
        return {a["slug"] for a in MANUAL_ARTICLES}
    except Exception as exc:  # fall back to protecting nothing extra, but say so
        print(f"[warn] could not load MANUAL_ARTICLES: {exc}")
        return set()


def main() -> None:
    parser = argparse.ArgumentParser(description="Noindex short auto articles (dry run by default).")
    parser.add_argument("--min-words", type=int, default=300, help="Articles below this stay out of Google")
    parser.add_argument("--min-age-days", type=int, default=2, help="Skip articles newer than this")
    parser.add_argument("--apply", action="store_true", help="Actually set is_noindex=True")
    args = parser.parse_args()

    protected_manual = manual_slugs()
    protected_gsc = load_protected_file()
    print(f"Protected from Search Console file: {len(protected_gsc)} slugs")
    cutoff = datetime.now(timezone.utc) - timedelta(days=args.min_age_days)

    db = SessionLocal()
    try:
        rows = (
            db.query(Article)
            .filter(Article.status == "PUBLISHED", Article.is_noindex == False)  # noqa: E712
            .all()
        )
        total_indexable = len(rows)
        targets, protected_hits = [], 0
        for art in rows:
            slug = art.slug or ""
            if slug in protected_manual or slug in protected_gsc or slug.startswith(PROTECTED_PREFIXES):
                protected_hits += 1
                continue
            pub = art.published_at or art.created_at
            if pub and pub.tzinfo is None:
                pub = pub.replace(tzinfo=timezone.utc)
            if pub and pub > cutoff:
                continue
            if word_count(art.content) >= args.min_words:
                continue
            targets.append(art)

        print(f"Indexable published articles now: {total_indexable}")
        print(f"Protected (manual, in Search Console file, or built-in list): {protected_hits}")
        print(f"Would set noindex (under {args.min_words} words, older than {args.min_age_days} days): {len(targets)}")
        for art in targets[:15]:
            print(f"  - {art.slug} ({word_count(art.content)} words)")

        if not args.apply:
            print("DRY RUN: no changes made. Re-run with --apply to change the database.")
            return

        for art in targets:
            art.is_noindex = True
        db.commit()
        print(f"APPLIED: {len(targets)} articles set to noindex.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
