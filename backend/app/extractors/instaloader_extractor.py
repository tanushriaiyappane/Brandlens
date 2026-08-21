import instaloader
import time
import os
from typing import Optional
from dotenv import load_dotenv
from app.models import ProfileData, Post

load_dotenv()

_L = instaloader.Instaloader(
    download_pictures=False,
    download_videos=False,
    download_video_thumbnails=False,
    download_comments=False,
    save_metadata=False,
    compress_json=False,
    quiet=True,
    user_agent=(
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    ),
)

SESSION_ACTIVE = False
_SESSION_USER = os.getenv("IG_SESSION_USER")

if _SESSION_USER:
    try:
        _L.load_session_from_file(_SESSION_USER)
        SESSION_ACTIVE = True
        print(f"[instaloader] session loaded: {_SESSION_USER}")
    except Exception as e:
        print(f"[instaloader] session load failed ({e}) - anonymous mode")
else:
    print("[instaloader] no IG_SESSION_USER in .env - anonymous mode")


def fetch(username: str, max_posts: int = 12, delay: float = 3.0) -> Optional[ProfileData]:
    """Fetch a public Instagram profile. Returns None if unreachable."""
    username = username.strip().lstrip("@").lower()

    try:
        p = instaloader.Profile.from_username(_L.context, username)
    except Exception as e:
        print(f"[instaloader] profile fetch failed for {username}: {e}")
        return None

    data = ProfileData(
        username=p.username,
        full_name=p.full_name or "",
        biography=p.biography or "",
        external_url=p.external_url,
        followers=p.followers,
        following=p.followees,
        media_count=p.mediacount,
        is_business=bool(getattr(p, "is_business_account", False)),
        ig_category=getattr(p, "business_category_name", None),
        is_verified=p.is_verified,
        is_private=p.is_private,
        profile_pic_url=p.profile_pic_url,
        source="live",
    )

    if p.is_private:
        print(f"[instaloader] {username} is private - metadata only")
        return data

    try:
        for i, post in enumerate(p.get_posts()):
            if i >= max_posts:
                break

            loc = None
            try:
                loc = post.location.name if post.location else None
            except Exception:
                pass

            data.posts.append(
                Post(
                    shortcode=post.shortcode,
                    caption=post.caption or "",
                    hashtags=list(post.caption_hashtags or []),
                    mentions=list(post.caption_mentions or []),
                    likes=post.likes,
                    comments=post.comments,
                    posted_at=post.date_utc,
                    is_video=post.is_video,
                    video_views=getattr(post, "video_view_count", None),
                    image_url=post.url,
                    location=loc,
                )
            )
            time.sleep(delay)

    except Exception as e:
        print(f"[instaloader] post fetch stopped early for {username} "
              f"after {len(data.posts)} posts: {e}")

    return data