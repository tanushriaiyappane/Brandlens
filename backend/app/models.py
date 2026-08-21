from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class Post(BaseModel):
    shortcode: str
    caption: str = ""
    hashtags: List[str] = []
    mentions: List[str] = []
    likes: int = 0
    comments: int = 0
    posted_at: Optional[datetime] = None
    is_video: bool = False
    video_views: Optional[int] = None
    image_url: Optional[str] = None
    location: Optional[str] = None

class ProfileData(BaseModel):
    username: str
    full_name: str = ""
    biography: str = ""
    external_url: Optional[str] = None
    followers: int = 0
    following: int = 0
    media_count: int = 0
    is_business: bool = False
    ig_category: Optional[str] = None
    is_verified: bool = False
    is_private: bool = False
    profile_pic_url: Optional[str] = None
    posts: List[Post] = []
    source: str = "unknown"          # live | cache | seed
    fetched_at: datetime = Field(default_factory=datetime.utcnow)