"""Loads real extracted profiles + estimated benchmark reference set."""
import json
from pathlib import Path
from datetime import datetime, timedelta
from app.models import ProfileData, Post
from app import cache
from seed_data import SEED
from benchmark_data import BENCHMARK

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# refine coarse categories on the real set
RECATEGORISE = {
    "nike": "sportswear",
    "kinleyind": "beverage",
    "myzudio": "apparel",
    "thelegendsaravanastores": "apparel",
    "silver_lady.in": "apparel",
    "anukriti.studio": "apparel",
}

category_map, by_category = {}, {}
counts = {"extracted": 0, "estimated": 0}


def build(rows, source):
    for (username, name, category, followers, following, media, bio, link, posts) in rows:
        category = RECATEGORISE.get(username, category)
        profile = ProfileData(
            username=username, full_name=name, biography=bio, external_url=link,
            followers=followers, following=following, media_count=media,
            is_business=True, ig_category=category, source=source,
        )
        for i, (likes, comments, reel, days_ago, loc, gist, tags) in enumerate(posts):
            profile.posts.append(Post(
                shortcode=f"{username}_{i}", caption=gist,
                hashtags=[t.strip() for t in tags.split(",") if t.strip()],
                likes=likes, comments=comments, is_video=(reel == "y"),
                posted_at=datetime.utcnow() - timedelta(days=max(days_ago, 0)),
                location="tagged" if loc == "y" else None,
            ))
        cache.save(profile, seed=True)
        category_map[username] = category
        by_category.setdefault(category, []).append(username)
        counts[source] += 1
        print(f"  [{source[:4]}] {username:26} {category:11} {followers:>12,}f  {len(posts)}p")


print(f"\nExtracted profiles ({len(SEED)}):")
build(SEED, "extracted")
print(f"\nEstimated benchmark set ({len(BENCHMARK)}):")
build(BENCHMARK, "estimated")

(DATA_DIR / "categories.json").write_text(json.dumps(category_map, indent=2), encoding="utf-8")
(DATA_DIR / "peer_groups.json").write_text(json.dumps(by_category, indent=2), encoding="utf-8")

print("\nPeer groups:")
for cat, members in sorted(by_category.items()):
    print(f"  {cat:12} {len(members):>2}  {', '.join(members)}")
print(f"\nTotal {sum(counts.values())} — {counts['extracted']} extracted, {counts['estimated']} estimated\n")