from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.analyzer import analyze
from app import cache

app = FastAPI(title="BrandLens API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {"status": "ok", "profiles": len(cache.list_seeded())}


@app.get("/api/profiles")
def profiles():
    """Directory of everything analysable — powers the demo picker."""
    out = []
    for u in cache.list_seeded():
        p = cache.load(u)
        if p:
            out.append({
                "username": p.username,
                "full_name": p.full_name,
                "category": p.ig_category,
                "followers": p.followers,
                "source": p.source,
            })
    return sorted(out, key=lambda x: -x["followers"])


@app.get("/api/analyze/{username}")
def do_analyze(username: str):
    return analyze(username)


@app.get("/api/compare/{a}/{b}")
def compare(a: str, b: str):
    ra, rb = analyze(a), analyze(b)
    if "error" in ra or "error" in rb:
        return {"error": "one or both profiles not found"}
    return {
        "a": {"profile": ra["profile"], "metrics": ra["metrics"], "diagnosis": ra["diagnosis"]},
        "b": {"profile": rb["profile"], "metrics": rb["metrics"], "diagnosis": rb["diagnosis"]},
    }