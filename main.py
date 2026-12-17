#!/usr/bin/env python3
"""Seedance 2.5 text-to-video example using the official Higgsfield Python SDK."""

from __future__ import annotations

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
import higgsfield_client

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env.local")

MODEL = "bytedance/seedance-2.5/text-to-video"
FAILED_STATUSES = {
    "failed": "failed",
    "canceled": "canceled",
    "cancelled": "canceled",
    "nsfw": "moderated",
}


def _video_url(result: dict) -> str | None:
    video = result.get("video")
    if isinstance(video, dict):
        url = video.get("url")
        if isinstance(url, str) and url.strip():
            return url.strip()
    return None


def main() -> int:
    if not os.environ.get("HF_KEY"):
        print(
            "HF_KEY is not set. Enter it locally in .env.local as key-id:key-secret.",
            file=sys.stderr,
        )
        return 2

    try:
        result = higgsfield_client.subscribe(
            MODEL,
            arguments={
                "prompt": "A cinematic scene at sunset",
                "duration": 5,
                "resolution": "720p",
                "aspect_ratio": "16:9",
            },
        )
    except Exception as exc:
        print(f"Higgsfield request failed: {exc}", file=sys.stderr)
        return 1

    if not isinstance(result, dict):
        print("Higgsfield returned an unexpected response.", file=sys.stderr)
        return 1

    status = str(result.get("status", "")).strip().lower()
    if status == "completed":
        url = _video_url(result)
        if not url:
            print("Request completed but no video URL was returned.", file=sys.stderr)
            return 1
        print(url)
        return 0

    if status in FAILED_STATUSES:
        label = FAILED_STATUSES[status]
        error = result.get("error")
        if error:
            print(f"Request {label}: {error}", file=sys.stderr)
        else:
            print(f"Request {label}.", file=sys.stderr)
        return 1

    print(f"Request ended with unexpected status: {status or 'unknown'}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
