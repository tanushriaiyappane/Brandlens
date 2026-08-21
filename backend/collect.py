"""Offline corpus builder. Run once, slowly, tonight."""
import sys, time, random
from app.extractors.instaloader_extractor import fetch, SESSION_ACTIVE
from app import cache

TARGETS = {
    "restaurant": ["anjapparsingapore", "anjappar_hk", "cugairestobar", "floatgastropub"],
    "fitness":    ["boxandcross", "cult.fit", "goldsgymindia"],
    "retail":     ["dreamerschocolate", "thetileboutique"],
    "realestate": ["dharamchandgarden"],
    "apparel":    ["thesouledstore", "bewakoofofficial"],
}

def main():
    if not SESSION_ACTIVE:
        sys.exit("ABORT: no session. Fix .env first.")

    flat = [(c, u) for c, us in TARGETS.items() for u in us]
    ok, failed = [], []

    for i, (cat, user) in enumerate(flat, 1):
        if cache.load(user):
            print(f"[{i}/{len(flat)}] {user} — already cached, skip")
            continue

        print(f"[{i}/{len(flat)}] fetching {user} ({cat})...")
        d = fetch(user, max_posts=12, delay=3.0)

        if d and d.followers:
            cache.save(d, seed=True)
            ok.append(user)
            print(f"    OK — {d.followers:,} followers, {len(d.posts)} posts, cat={d.ig_category}")
        else:
            failed.append(user)
            print(f"    FAILED")

        gap = random.uniform(25, 45)
        print(f"    sleeping {gap:.0f}s")
        time.sleep(gap)

    print(f"\nDONE. ok={len(ok)} failed={len(failed)}")
    if failed:
        print("failed:", ", ".join(failed))

if __name__ == "__main__":
    main()