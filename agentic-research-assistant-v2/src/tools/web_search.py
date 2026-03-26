from __future__ import annotations

from typing import Dict, List
from urllib.parse import quote_plus

import requests
from bs4 import BeautifulSoup

REQUEST_TIMEOUT = 10
DEFAULT_MAX_RESULTS = 5

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )
}


def fallback_results(query: str, max_results: int) -> List[Dict[str, str]]:
    return [
        {
            "title": f"Background result for: {query}",
            "snippet": "Fallback result used because live search was unavailable.",
            "url": "https://example.com/background",
        },
        {
            "title": f"Overview source for: {query}",
            "snippet": "This placeholder result keeps the prototype functional during testing.",
            "url": "https://example.com/overview",
        },
        {
            "title": f"Summary source for: {query}",
            "snippet": "Replace this later with a stronger search or retrieval system.",
            "url": "https://example.com/summary",
        },
    ][:max_results]


def search_web(query: str, max_results: int = DEFAULT_MAX_RESULTS) -> List[Dict[str, str]]:
    url = f"https://html.duckduckgo.com/html/?q={quote_plus(query)}"

    try:
        response = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
    except requests.RequestException:
        return fallback_results(query, max_results)

    soup = BeautifulSoup(response.text, "html.parser")
    results: List[Dict[str, str]] = []

    for result in soup.select(".result"):
        title_el = result.select_one(".result__title")
        snippet_el = result.select_one(".result__snippet")
        link_el = result.select_one(".result__url") or result.select_one("a.result__a")

        title = title_el.get_text(" ", strip=True) if title_el else "Untitled"
        snippet = snippet_el.get_text(" ", strip=True) if snippet_el else ""
        href = link_el.get("href", "") if link_el and link_el.has_attr("href") else ""
        link_text = link_el.get_text(" ", strip=True) if link_el else ""
        final_url = href or link_text or "https://example.com"

        if title:
            results.append(
                {
                    "title": title,
                    "snippet": snippet,
                    "url": final_url,
                }
            )

        if len(results) >= max_results:
            break

    return results if results else fallback_results(query, max_results)
