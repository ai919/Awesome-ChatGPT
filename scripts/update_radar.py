#!/usr/bin/env python3
"""每日雷达自动更新：抓 GitHub 近期 AI 热门项目，写入 docs/radar.md 自动区。
仅用标准库；由 GitHub Actions 每日运行（见 .github/workflows/daily-radar.yml）。
人工精选区在标记之外，不会被覆盖。
"""
import datetime
import json
import os
import re
import sys
import urllib.parse
import urllib.request

REPO = "ai919/Awesome-ChatGPT"
RADAR_PATH = os.path.join(os.path.dirname(__file__), "..", "docs", "radar.md")
START = "<!-- AUTO-RADAR:START -->"
END = "<!-- AUTO-RADAR:END -->"
TOPICS = ["chatgpt", "openai", "ai-agents", "mcp", "prompt-engineering", "codex"]


def api(path, params=None):
    url = "https://api.github.com" + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                "User-Agent": "awesome-chatgpt-radar"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def clean(text, limit=90):
    text = re.sub(r"\s+", " ", (text or "")).replace("|", "/").strip()
    return text[:limit] + ("…" if len(text) > limit else "")


def main():
    today = datetime.date.today()
    since = (today - datetime.timedelta(days=30)).isoformat()
    found = {}
    for topic in TOPICS:
        try:
            data = api("/search/repositories", {
                "q": f"topic:{topic} created:>{since} stars:>30",
                "sort": "stars", "order": "desc", "per_page": 10,
            })
        except Exception as exc:  # 单个主题失败不拖垮整轮
            print(f"warn: topic {topic} failed: {exc}", file=sys.stderr)
            continue
        for item in data.get("items", []):
            if item["full_name"] == REPO or item.get("archived") or item.get("fork"):
                continue
            found[item["full_name"]] = item
    if not found:
        print("no candidates fetched; keep existing radar", file=sys.stderr)
        return 0
    items = sorted(found.values(), key=lambda x: -x["stargazers_count"])[:15]

    try:
        own = api(f"/repos/{REPO}")
        own_line = f"本仓当前 **{own['stargazers_count']} stars / {own['forks_count']} forks**（目标 1000 stars）。"
    except Exception:
        own_line = ""

    lines = [START, "", f"## 🤖 自动雷达（{today.isoformat()} 更新）", ""]
    if own_line:
        lines += [own_line, ""]
    lines += ["近 30 天新晋高星 AI 项目（GitHub Actions 每日自动抓取，人工精选见上方本周精选）：", "",
              "| 项目 | 星数 | 简介 |", "| :--- | :--- | :--- |"]
    for it in items:
        home = (it.get("homepage") or "").strip()
        # 仓库 homepage 元数据若为合法 http(s) 链接且非 GitHub 本站，附官网入口（Issue #22 建议）
        home_link = ""
        if re.match(r"^https?://[^\s|()]+$", home) and "github.com" not in home:
            home_link = f" · [官网]({home})"
        lines.append(f"| [{it['full_name']}]({it['html_url']}){home_link} | {it['stargazers_count']:,} | {clean(it.get('description'))} |")
    lines += ["", END]
    block = "\n".join(lines)

    with open(RADAR_PATH, encoding="utf-8") as fh:
        content = fh.read()
    if START in content and END in content:
        content = re.sub(re.escape(START) + r".*?" + re.escape(END), block, content, flags=re.S)
    else:
        content = content.rstrip() + "\n\n" + block + "\n"
    with open(RADAR_PATH, "w", encoding="utf-8") as fh:
        fh.write(content)
    print(f"radar updated: {len(items)} projects, {today}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
