import json
from pathlib import Path
from typing import Optional
from app.models import ProfileData

SEED_DIR = Path(__file__).resolve().parents[2] / "data" / "seed"
CACHE_DIR = Path(__file__).resolve().parents[1] / "cache"
SEED_DIR.mkdir(parents=True, exist_ok=True)
CACHE_DIR.mkdir(parents=True, exist_ok=True)

TRUSTED_SOURCES = ("extracted", "estimated", "live")


def _norm(u: str) -> str:
    return u.strip().lstrip("@").lower()


def save(data: ProfileData, seed: bool = False) -> Path:
    d = SEED_DIR if seed else CACHE_DIR
    path = d / f"{_norm(data.username)}.json"
    path.write_text(data.model_dump_json(indent=2), encoding="utf-8")
    return path


def load(username: str) -> Optional[ProfileData]:
    u = _norm(username)
    for d, fallback_src in ((CACHE_DIR, "cache"), (SEED_DIR, "seed")):
        p = d / f"{u}.json"
        if p.exists():
            try:
                obj = ProfileData(**json.loads(p.read_text(encoding="utf-8")))
                # preserve provenance written at seed time
                if obj.source not in TRUSTED_SOURCES:
                    obj.source = fallback_src
                return obj
            except Exception as e:
                print(f"[cache] corrupt {p}: {e}")
    return None


def list_seeded() -> list[str]:
    return sorted(p.stem for p in SEED_DIR.glob("*.json"))