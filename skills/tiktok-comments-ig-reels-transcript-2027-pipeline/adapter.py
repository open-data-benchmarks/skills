#!/usr/bin/env python3
"""Zero-dependency TikTok Comments ($0.56/1K) + Instagram Reels Transcript ($0.93/1K) pipeline helper.

Offline by default ($0). Only calls live EveryInfra endpoints when --execute is passed with EVERYINFRA_API_KEY.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.request
from typing import Any, Callable

SOCIAL_ENDPOINT = "https://api.everyinfra.com/api/v1/social"
JOBS_BASE_URL = "https://api.everyinfra.com/api/v1/jobs"

TIKTOK_COMMENTS_USD_PER_CALL = 0.000556
TIKTOK_COMMENTS_USD_PER_1K = 0.56
IG_TRANSCRIPT_USD_PER_CALL = 0.000931
IG_TRANSCRIPT_USD_PER_1K = 0.93
ASYNC_THRESHOLD_SEC = 60


def build_tiktok_comments_request(url: str, page_token: str | None = None) -> dict[str, Any]:
    """Build a TikTok comments request payload supporting cursor pagination via page_token."""
    clean_url = url.strip()
    if not clean_url:
        raise ValueError("TikTok video 'url' is required.")
    params: dict[str, Any] = {"url": clean_url}
    if page_token and page_token.strip():
        params["page_token"] = page_token.strip()
    return {
        "method": "POST",
        "endpoint": SOCIAL_ENDPOINT,
        "payload": {
            "platform": "tiktok",
            "action": "comments",
            "params": params,
        },
        "estimated_usd_per_call": TIKTOK_COMMENTS_USD_PER_CALL,
        "estimated_usd_per_1k": TIKTOK_COMMENTS_USD_PER_1K,
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": "https://everyinfra.com/en/tiktok-api?ref=d2-skill31-ttig-1231",
    }


def build_ig_transcript_request(
    url: str,
    duration_sec: int | None = None,
    force_async: bool = False,
    extract: str | None = None,
    preset: str | None = None,
) -> dict[str, Any]:
    """Build an Instagram post_transcript request, routing >60s videos to mode='async' (HTTP 202)."""
    clean_url = url.strip()
    if not clean_url:
        raise ValueError("Instagram post/reel 'url' is required.")

    use_async = bool(force_async or (duration_sec is not None and duration_sec > ASYNC_THRESHOLD_SEC))
    params: dict[str, Any] = {"url": clean_url}
    if extract and extract.strip():
        params["extract"] = extract.strip()
    if preset and preset.strip():
        params["preset"] = preset.strip()

    payload: dict[str, Any] = {
        "platform": "instagram",
        "action": "post_transcript",
        "params": params,
    }
    if use_async:
        payload["mode"] = "async"

    return {
        "method": "POST",
        "endpoint": SOCIAL_ENDPOINT,
        "execution_mode": "async" if use_async else "sync",
        "expected_http_status": 202 if use_async else 200,
        "poll_endpoint_template": f"{JOBS_BASE_URL}/{{job_id}}" if use_async else None,
        "payload": payload,
        "estimated_usd_per_call": IG_TRANSCRIPT_USD_PER_CALL,
        "estimated_usd_per_1k": IG_TRANSCRIPT_USD_PER_1K,
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": "https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-skill31-ttig-1231",
    }


def estimate_pipeline_budget_usd(tiktok_pages: int, ig_transcripts: int) -> dict[str, Any]:
    """Compute exact USD pay-as-you-go budget for combined TikTok comments + IG transcripts."""
    if tiktok_pages < 0 or ig_transcripts < 0:
        raise ValueError("tiktok_pages and ig_transcripts must be >= 0")
    tt_usd = round(tiktok_pages * TIKTOK_COMMENTS_USD_PER_CALL, 4)
    ig_usd = round(ig_transcripts * IG_TRANSCRIPT_USD_PER_CALL, 4)
    total_usd = round(tt_usd + ig_usd, 4)
    return {
        "tiktok_comment_pages": tiktok_pages,
        "tiktok_rate_per_1k_usd": TIKTOK_COMMENTS_USD_PER_1K,
        "tiktok_cost_usd": tt_usd,
        "ig_transcript_calls": ig_transcripts,
        "ig_rate_per_1k_usd": IG_TRANSCRIPT_USD_PER_1K,
        "ig_cost_usd": ig_usd,
        "total_usd": total_usd,
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "comparison_urls": [
            "https://everyinfra.com/en/alternatives/apify?ref=d2-skill31-ttig-1231",
            "https://everyinfra.com/en/alternatives/serpapi?ref=d2-skill31-ttig-1231",
        ],
    }


def _http_json(url: str, api_key: str, payload: dict[str, Any] | None = None) -> tuple[int, dict[str, Any]]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method="POST" if payload is not None else "GET",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "tiktok-ig-transcript-2027-pipeline/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))


def collect_tiktok_comments_pages(
    url: str,
    api_key: str,
    max_pages: int = 3,
    requester: Callable[[str, str, dict[str, Any] | None], tuple[int, dict[str, Any]]] = _http_json,
) -> dict[str, Any]:
    """Fetch up to max_pages of TikTok comments by chaining page_token cursors."""
    if max_pages < 1:
        raise ValueError("max_pages must be >= 1")
    all_comments: list[Any] = []
    page_token: str | None = None
    pages_fetched = 0

    for _ in range(max_pages):
        spec = build_tiktok_comments_request(url, page_token=page_token)
        status, body = requester(spec["endpoint"], api_key, spec["payload"])
        pages_fetched += 1
        data = body.get("data", body)
        items = data.get("comments") or data.get("items") or []
        if isinstance(items, list):
            all_comments.extend(items)
        next_token = data.get("next_page_token") or data.get("page_token") or body.get("next_page_token")
        if status != 200 or not next_token:
            break
        page_token = str(next_token)

    return {
        "url": url,
        "pages_fetched": pages_fetched,
        "comments_count": len(all_comments),
        "comments": all_comments,
        "estimated_usd": round(pages_fetched * TIKTOK_COMMENTS_USD_PER_CALL, 6),
    }


def poll_async_job(
    job_id: str,
    api_key: str,
    max_polls: int = 12,
    interval_sec: float = 3.0,
    requester: Callable[[str, str, dict[str, Any] | None], tuple[int, dict[str, Any]]] = _http_json,
    sleeper: Callable[[float], None] = time.sleep,
) -> dict[str, Any]:
    """Poll GET /api/v1/jobs/{job_id} until completed/failed or max_polls reached."""
    clean_id = job_id.strip()
    if not clean_id:
        raise ValueError("job_id is required.")
    job_url = f"{JOBS_BASE_URL}/{clean_id}"
    last_body: dict[str, Any] = {}
    for idx in range(max_polls):
        _, last_body = requester(job_url, api_key, None)
        state = str(last_body.get("status") or last_body.get("data", {}).get("status") or "").lower()
        if state in {"completed", "succeeded", "done", "failed", "error"}:
            return {"job_id": clean_id, "polls": idx + 1, "status": state, "response": last_body}
        if idx + 1 < max_polls and interval_sec > 0:
            sleeper(interval_sec)
    return {"job_id": clean_id, "polls": max_polls, "status": "timeout", "response": last_body}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="TikTok comments ($0.56/1K) + Instagram Reels transcript ($0.93/1K) pipeline helper."
    )
    parser.add_argument("--mode", choices=["tiktok-comments", "ig-transcript", "budget"], default="tiktok-comments")
    parser.add_argument("--url", default="")
    parser.add_argument("--page-token", default=None)
    parser.add_argument("--max-pages", type=int, default=3)
    parser.add_argument("--duration-sec", type=int, default=None)
    parser.add_argument("--force-async", action="store_true")
    parser.add_argument("--extract", default=None)
    parser.add_argument("--preset", default=None)
    parser.add_argument("--tiktok-pages", type=int, default=20000)
    parser.add_argument("--ig-transcripts", type=int, default=5000)
    parser.add_argument("--execute", action="store_true", help="Run live API calls using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "budget":
        out = estimate_pipeline_budget_usd(args.tiktok_pages, args.ig_transcripts)
    elif args.mode == "tiktok-comments":
        if args.execute:
            key = os.environ.get("EVERYINFRA_API_KEY", "").strip()
            if not key:
                print("ERROR: EVERYINFRA_API_KEY is required with --execute.", file=sys.stderr)
                return 2
            out = collect_tiktok_comments_pages(args.url, key, max_pages=args.max_pages)
        else:
            out = build_tiktok_comments_request(args.url, page_token=args.page_token)
    else:
        spec = build_ig_transcript_request(
            args.url,
            duration_sec=args.duration_sec,
            force_async=args.force_async,
            extract=args.extract,
            preset=args.preset,
        )
        if args.execute:
            key = os.environ.get("EVERYINFRA_API_KEY", "").strip()
            if not key:
                print("ERROR: EVERYINFRA_API_KEY is required with --execute.", file=sys.stderr)
                return 2
            status, body = _http_json(spec["endpoint"], key, spec["payload"])
            spec["live_http_status"] = status
            spec["live_response"] = body
            job_id = body.get("job_id") or body.get("data", {}).get("job_id")
            if status == 202 and job_id:
                spec["polled_job"] = poll_async_job(str(job_id), key)
        out = spec

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
