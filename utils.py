"""
共通ユーティリティ関数

試験監督バイト職位取得ツールで使用される共通の関数を提供します。
"""

from __future__ import annotations

from typing import Dict, Iterable, List, Tuple

import requests

# SerpApi 設定
SERP_API_ENDPOINT = "https://serpapi.com/search.json"
SEARCH_QUERY = "試験監督 バイト"
SEARCH_LOCATION = "Tokyo, Japan"
DEFAULT_LANG = "ja"


def fetch_jobs(api_key: str) -> List[dict]:
    """
    SerpApi から職位データを取得
    
    Args:
        api_key: SerpApi の API キー
        
    Returns:
        職位データのリスト
        
    Raises:
        ValueError: API キーが空の場合
        RuntimeError: API リクエストが失敗した場合
    """
    if not api_key:
        raise ValueError("SerpApi キーが設定されていません。")

    response = requests.get(
        SERP_API_ENDPOINT,
        params={
            "engine": "google_jobs",
            "q": SEARCH_QUERY,
            "location": SEARCH_LOCATION,
            "hl": DEFAULT_LANG,
            "api_key": api_key,
        },
        timeout=10,
    )

    if response.status_code != requests.codes.ok:
        raise RuntimeError(
            f"SerpApi リクエスト失敗、HTTP {response.status_code}: {response.text}"
        )

    data = response.json()
    error_message = data.get("error")
    if error_message:
        raise RuntimeError(f"SerpApi エラー：{error_message}")

    jobs = data.get("jobs_results", [])
    return jobs


def extract_link(job: dict) -> str | None:
    """
    職位データからリンクを抽出
    
    優先順序：
    1. apply_options.link
    2. apply_link / application_link / link
    3. detected_extensions.apply_link
    4. share_link
    
    Args:
        job: 職位データの辞書
        
    Returns:
        抽出されたリンク、見つからない場合は None
    """
    # 優先: apply_options.link
    apply_options = job.get("apply_options") or []
    for option in apply_options:
        link = option.get("link")
        if link:
            return link

    # 次選フィールド
    for key in ("apply_link", "application_link", "link"):
        link = job.get(key)
        if link:
            return link

    detected = job.get("detected_extensions") or {}
    return detected.get("apply_link") or job.get("share_link")


def normalize_jobs(
    jobs: Iterable[dict], default_post_date: str = "データなし"
) -> List[Dict[str, str]]:
    """
    元の職位データを標準化し、重複を除去
    
    重複除去ルール：(title, url) を一意の識別子として使用
    
    Args:
        jobs: 職位データのイテレータ
        default_post_date: 投稿日時が取得できない場合のデフォルト値
        
    Returns:
        標準化され、重複が除去された職位データのリスト
    """
    normalized: Dict[Tuple[str, str], Dict[str, str]] = {}

    for job in jobs:
        title = (job.get("title") or "").strip()
        url = extract_link(job)
        # タイトルまたはリンクが空の場合は、このデータをスキップ
        if not title or not url:
            continue

        # 投稿日時を抽出
        detected_ext = job.get("detected_extensions") or {}
        post_date = (
            detected_ext.get("posted_at")
            or job.get("posted_at")
            or detected_ext.get("posted_at_time")
            or default_post_date
        )

        # (title, url) を一意のキーとして使用して重複を除去
        key = (title, url)
        if key not in normalized:
            normalized[key] = {
                "title": title,
                "post_date": post_date,
                "url": url,
            }

    return list(normalized.values())



