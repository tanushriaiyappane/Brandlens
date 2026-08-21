"""Derives metrics, benchmarks, and diagnoses from raw profile data."""
import json
import re
from pathlib import Path
from statistics import mean, median
from datetime import datetime
from app.models import ProfileData
from app import cache

DATA = Path(__file__).resolve().parents[2] / "data"


def _peers():
    return json.loads((DATA / "peer_groups.json").read_text(encoding="utf-8"))


def _tier(f: int) -> str:
    if f < 1_000:      return "nano"
    if f < 10_000:     return "micro"
    if f < 100_000:    return "mid"
    if f < 1_000_000:  return "macro"
    return "mega"


def _top(items, n):
    c = {}
    for i in items:
        c[i] = c.get(i, 0) + 1
    return sorted(c.items(), key=lambda x: -x[1])[:n]


# ---------------- METRICS ----------------

def metrics(p: ProfileData) -> dict:
    posts = p.posts
    if not posts:
        return {"error": "no posts"}

    likes = [x.likes for x in posts]
    comments = [x.comments for x in posts]
    eng_total = sum(likes) + sum(comments)
    er = (eng_total / len(posts)) / p.followers * 100 if p.followers else 0

    days = sorted((datetime.utcnow() - x.posted_at).days for x in posts if x.posted_at)
    newest = days[0] if days else None
    span = max(days[-1] - days[0], 1) if days else 1

    raw_cadence = len(posts) / (span / 7)

    if newest is None:   status = "unknown"
    elif newest > 90:    status = "dormant"
    elif newest > 30:    status = "stalled"
    elif newest > 14:    status = "slowing"
    else:                status = "active"

    effective_cadence = 0.0 if status == "dormant" else round(min(raw_cadence, 14), 2)

    if span < 7 or len(posts) < 5:
        confidence = "low"
    else:
        confidence = "high"

    reels = sum(1 for x in posts if x.is_video)
    tag_counts = [len(x.hashtags) for x in posts]
    all_tags = [t.lower() for x in posts for t in x.hashtags]

    return {
        "followers": p.followers,
        "following": p.following,
        "total_posts": p.media_count,
        "sampled_posts": len(posts),
        "follower_tier": _tier(p.followers),
        "avg_likes": round(mean(likes)),
        "median_likes": round(median(likes)),
        "avg_comments": round(mean(comments), 1),
        "engagement_rate": round(er, 3),
        "comment_ratio": round(sum(comments) / max(sum(likes), 1) * 100, 2),
        "posts_per_week": effective_cadence,
        "raw_cadence": round(raw_cadence, 2),
        "activity_status": status,
        "days_since_last_post": newest,
        "observation_window_days": span,
        "cadence_confidence": confidence,
        "reel_pct": round(reels / len(posts) * 100),
        "avg_hashtags": round(mean(tag_counts), 1),
        "unique_hashtags": len(set(all_tags)),
        "top_hashtags": [t for t, _ in _top(all_tags, 8)],
        "location_tag_pct": round(sum(1 for x in posts if x.location) / len(posts) * 100),
        "follower_following_ratio": round(p.followers / max(p.following, 1)),
    }


# ---------------- BENCHMARKING ----------------

def benchmark(p: ProfileData, m: dict) -> dict:
    groups = _peers()
    cat = p.ig_category
    members = [u for u in groups.get(cat, []) if u != p.username]

    scope = cat
    if len(members) < 2:
        members = [u for g in groups.values() for u in g if u != p.username]
        scope = "all profiles"

    peer_m = []
    for u in members:
        d = cache.load(u)
        if d:
            mm = metrics(d)
            if "error" not in mm:
                peer_m.append((u, mm, d))

    if not peer_m:
        return {"available": False}

    my_tier = m["follower_tier"]
    tier_peers = [(u, mm) for u, mm, _ in peer_m if mm.get("follower_tier") == my_tier]
    er_basis = tier_peers if tier_peers else [(u, mm) for u, mm, _ in peer_m]
    er_note = "same-size peers" if tier_peers else "all peers (no same-size peer available)"

    def rank(key):
        vals = sorted(
            [(u, mm[key]) for u, mm, _ in peer_m] + [(p.username, m[key])],
            key=lambda x: -x[1],
        )
        return [u for u, _ in vals].index(p.username) + 1, len(vals)

    out = {
        "available": True,
        "scope": scope,
        "peer_count": len(peer_m),
        "peers": [u for u, _, _ in peer_m],
        "er_basis": er_note,
        "dimensions": {},
    }

    for key, label in [
        ("engagement_rate", "Engagement rate"),
        ("posts_per_week", "Posting cadence"),
        ("reel_pct", "Reel adoption"),
        ("followers", "Audience size"),
        ("avg_hashtags", "Hashtag usage"),
    ]:
        basis = er_basis if key == "engagement_rate" else [(u, mm) for u, mm, _ in peer_m]
        vals = [mm[key] for _, mm in basis if isinstance(mm.get(key), (int, float))]
        a = mean(vals) if vals else 0
        mine = m[key]
        pos, total = rank(key)
        out["dimensions"][key] = {
            "label": label,
            "value": mine,
            "peer_avg": round(a, 3),
            "delta_pct": round((mine - a) / a * 100) if a else 0,
            "rank": pos,
            "of": total,
        }

    out["peer_detail"] = [
        {
            "username": u,
            "full_name": prof.full_name,
            "source": prof.source,
            "followers": mm["followers"],
            "engagement_rate": mm["engagement_rate"],
            "posts_per_week": mm["posts_per_week"],
            "reel_pct": mm["reel_pct"],
            "avg_likes": mm["avg_likes"],
            "avg_comments": mm["avg_comments"],
            "avg_hashtags": mm["avg_hashtags"],
            "activity_status": mm["activity_status"],
            "days_since_last_post": mm["days_since_last_post"],
        }
        for u, mm, prof in peer_m
    ]
    return out


# ---------------- PROFILE AUDIT ----------------

CONTACT_RX = {
    "phone": r"\b(?:\+?\d[\d\s-]{8,})\b|whats\s?app",
    "email": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "location": r"\b(chennai|pondicherry|puducherry|bangalore|bengaluru|surat|coimbatore|"
                r"adyar|velachery|padi|t\.?\s?nagar|madras|guindy|kattankulathur|vellore|"
                r"hong ?kong|singapore|oregon|beaverton)\b",
}


def profile_audit(p: ProfileData) -> dict:
    bio = p.biography or ""
    checks = {
        "has_bio": bool(bio.strip()),
        "bio_length_ok": 60 <= len(bio) <= 250,
        "has_link": bool(p.external_url),
        "has_phone": bool(re.search(CONTACT_RX["phone"], bio, re.I)),
        "has_email": bool(re.search(CONTACT_RX["email"], bio, re.I)),
        "has_location": bool(re.search(CONTACT_RX["location"], bio, re.I)),
        "business_account": p.is_business,
    }
    return {
        "checks": checks,
        "completeness_score": round(sum(checks.values()) / len(checks) * 100),
    }


# ---------------- DIAGNOSIS ----------------

SEV = {"critical": 30, "high": 15, "medium": 8, "low": 3}


def diagnose(p: ProfileData, m: dict, b: dict, a: dict) -> dict:
    strengths, weaknesses, actions = [], [], []

    status = m.get("activity_status")
    dormant = status == "dormant"
    d = m.get("days_since_last_post")

    # --- activity ---
    if dormant:
        weaknesses.append({
            "severity": "critical",
            "title": "Account is dormant",
            "detail": f"Most recent post is {d} days old. The account is effectively "
                      f"inactive and invisible in follower feeds.",
        })
        actions.append("Resume posting immediately — target 2 posts/week for 30 days "
                       "to re-enter follower feeds.")
    elif status == "stalled":
        weaknesses.append({
            "severity": "high",
            "title": "Posting has stalled",
            "detail": f"No post in {d} days. Reach decays sharply after 30 days of silence.",
        })
        actions.append("Re-establish a weekly posting rhythm.")
    elif status == "slowing":
        weaknesses.append({
            "severity": "medium",
            "title": "Publishing rhythm slipping",
            "detail": f"Last post {d} days ago.",
        })
    elif status == "active":
        strengths.append(f"Actively publishing — last post {d} day(s) ago.")

    # --- benchmark-driven ---
    if b.get("available"):
        dims = b["dimensions"]

        er = dims["engagement_rate"]
        if er["delta_pct"] > 20:
            if dormant:
                pass  # dormant accounts get no engagement credit
            elif m["followers"] < 1000:
                strengths.append(
                    f"Engagement rate {er['value']}% is high, though small-audience "
                    f"accounts inflate this metric — not directly comparable to larger peers.")
            else:
                strengths.append(
                    f"Engagement rate {er['value']}% is {er['delta_pct']}% above "
                    f"{b['scope']} average ({b['er_basis']}).")
        elif er["delta_pct"] < -30 and not dormant:
            weaknesses.append({
                "severity": "high",
                "title": "Engagement below category",
                "detail": f"{er['value']}% vs {b['scope']} average {er['peer_avg']}% "
                          f"({er['delta_pct']}%). Ranked {er['rank']} of {er['of']}.",
            })
            actions.append("Add an explicit call-to-action to every caption — "
                           "a question, poll, or 'comment below'.")

        cd = dims["posts_per_week"]
        if not dormant and cd["delta_pct"] < -40:
            weaknesses.append({
                "severity": "medium",
                "title": "Publishing less than peers",
                "detail": f"{cd['value']} posts/week vs peer average "
                          f"{round(cd['peer_avg'], 1)}.",
            })
            actions.append(f"Increase cadence toward {round(cd['peer_avg'], 1)} "
                           f"posts/week to match category norm.")

        rp = dims["reel_pct"]
        if rp["value"] < 40 and rp["peer_avg"] > 50:
            weaknesses.append({
                "severity": "medium",
                "title": "Under-using Reels",
                "detail": f"{rp['value']}% of posts are Reels vs "
                          f"{round(rp['peer_avg'])}% for peers. Reels carry "
                          f"materially higher organic reach.",
            })
            actions.append("Shift at least half of output to Reels — the format "
                           "peers are winning reach with.")
        elif rp["value"] >= 80:
            strengths.append(f"Strong Reel-first strategy — {rp['value']}% of recent "
                             f"posts are video.")

        fs = dims["followers"]
        if fs["rank"] == fs["of"] and fs["delta_pct"] < -80:
            weaknesses.append({
                "severity": "high",
                "title": "Audience far below category",
                "detail": f"{m['followers']:,} followers vs {b['scope']} average "
                          f"{round(fs['peer_avg']):,} — ranked last of {fs['of']}.",
            })
            actions.append("Audience growth is the primary constraint — "
                           "cross-promote from website, email, and offline touchpoints.")

    # --- engagement quality ---
    if not dormant and m["comment_ratio"] < 0.3 and m["avg_likes"] > 100:
        weaknesses.append({
            "severity": "medium",
            "title": "Likes without conversation",
            "detail": f"Comment-to-like ratio is {m['comment_ratio']}% — "
                      f"the audience is passive.",
        })
        actions.append("Post prompts that require a reply, not just a scroll.")

    # --- profile hygiene ---
    c = a["checks"]
    if not c["has_link"]:
        weaknesses.append({
            "severity": "high",
            "title": "No link in bio",
            "detail": "No conversion path from profile to website, booking, or catalogue.",
        })
        actions.append("Add a link in bio — website, WhatsApp, or a link hub.")
    if not (c["has_phone"] or c["has_email"]):
        weaknesses.append({
            "severity": "medium",
            "title": "No contact method in bio",
            "detail": "Prospective customers cannot reach the business directly.",
        })
        actions.append("Add a WhatsApp number or email to the bio.")
    if not c["has_location"]:
        weaknesses.append({
            "severity": "low",
            "title": "No location in bio",
            "detail": "Reduces discoverability in local search.",
        })
        actions.append("State the city in the bio.")
    if not c["bio_length_ok"] and c["has_bio"]:
        weaknesses.append({
            "severity": "low",
            "title": "Bio length suboptimal",
            "detail": f"Bio is {len(p.biography)} characters — aim for 60–250.",
        })

    if m["location_tag_pct"] < 20:
        actions.append("Geo-tag posts — location tags surface content in local discovery.")

    if m["avg_hashtags"] < 3:
        weaknesses.append({
            "severity": "low",
            "title": "Minimal hashtag usage",
            "detail": f"Average {m['avg_hashtags']} hashtags per post.",
        })
        actions.append("Use 5–10 relevant hashtags mixing branded and category terms.")
    elif m["avg_hashtags"] > 15:
        weaknesses.append({
            "severity": "low",
            "title": "Hashtag over-use",
            "detail": f"Average {m['avg_hashtags']} per post reads as spam.",
        })

    penalty = sum(SEV[w["severity"]] for w in weaknesses)
    health = max(0, min(100, round(100 - penalty + len(strengths) * 5)))
    grade = ("A" if health >= 85 else "B" if health >= 70 else
             "C" if health >= 55 else "D" if health >= 40 else "F")

    return {
        "health_score": health,
        "grade": grade,
        "activity_status": status,
        "strengths": strengths,
        "weaknesses": sorted(weaknesses, key=lambda w: SEV[w["severity"]], reverse=True),
        "actions": actions[:6],
    }


# ---------------- ORCHESTRATOR ----------------

def analyze(username: str) -> dict:
    p = cache.load(username)
    if not p:
        return {"error": f"'{username}' not found in corpus",
                "available": cache.list_seeded()}

    m = metrics(p)
    if "error" in m:
        return {"error": "profile has no posts to analyse"}

    a = profile_audit(p)
    b = benchmark(p, m)
    dg = diagnose(p, m, b, a)

    return {
        "profile": {
            "username": p.username,
            "full_name": p.full_name,
            "biography": p.biography,
            "category": p.ig_category,
            "external_url": p.external_url,
            "source": p.source,
        },
        "metrics": m,
        "audit": a,
        "benchmark": b,
        "diagnosis": dg,
        "posts": [
            {
                "caption": x.caption,
                "likes": x.likes,
                "comments": x.comments,
                "is_reel": x.is_video,
                "hashtags": x.hashtags,
                "days_ago": (datetime.utcnow() - x.posted_at).days if x.posted_at else None,
            }
            for x in p.posts
        ],
    }