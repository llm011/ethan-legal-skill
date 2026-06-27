#!/usr/bin/env python3
"""解析法院短信 / 送达链接，提取案号、当事人、平台与下载参数。

用法：
    python court_sms_parse.py "短信全文或送达URL"
    echo "短信全文" | python court_sms_parse.py

输出 JSON：{type, court, case_no, parties, platform, download_params, raw_links}
不下载文书——下载用 curl/网络工具按 download_params 执行（见 case-intake.md）。
只用 Python 标准库。
"""
from __future__ import annotations

import json
import re
import sys
from urllib.parse import parse_qs, urlparse

# 已知送达平台：路径特征 → 平台标识 + 下载策略
PLATFORMS = [
    ("zxfw.court.gov.cn", r"/zxfw/", "全国法院统一送达平台", "api_first",
     ["qdbh", "sdbh", "sdsin"]),
    ("sd.gdems.com", r"/v3/dzsd/", "广东法院电子送达", "browser_only", []),
    ("jysd.10102368.com", r"", "集约送达平台", "browser_only", []),
    ("dzsd.hbfy.gov.cn", r"", "湖北电子送达", "browser_only", []),
    ("sfpt.cdfy12368.gov.cn", r"", "司法送达网", "browser_only", []),
]

CASE_NO_RE = re.compile(r"[（(〔\[]\s*(\d{4})\s*[）)〕\]]\s*[^,，。\s]{0,12}?[初终再特民刑行执][^,，。\s]*?\d+\s*号")
COURT_RE = re.compile(r"【([^】]*?(?:法院|人民法院)[^】]*?)】")
COURT_INLINE_RE = re.compile(r"([一-龥]{2,}?(?:中级|基层|高级)?人民法院)")
URL_RE = re.compile(r"https?://[^\s一-龥]+")


def classify(text: str, has_link: bool) -> str:
    if has_link and re.search(r"送达|文书|查收", text):
        return "文书送达"
    if re.search(r"已立案|立案通知|予以立案", text):
        return "立案通知"
    if re.search(r"开庭|传票|出庭", text):
        return "开庭提醒"
    return "信息通知"


def match_platform(url: str):
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    # 法院送达链接常把参数放在 # 片段之后（如 /#/pages/...?qdbh=..），query 为空，
    # 需同时从 fragment 里取查询串。
    query = parsed.query
    if "?" in parsed.fragment:
        query = query + "&" + parsed.fragment.split("?", 1)[1] if query else parsed.fragment.split("?", 1)[1]
    for domain, path_re, name, strategy, params in PLATFORMS:
        if domain in host or (path_re and re.search(path_re, url)):
            qs = parse_qs(query)
            extracted = {p: qs.get(p, [""])[0] for p in params} if params else {}
            return {"platform": name, "canonical_domain": domain,
                    "download_strategy": strategy, "params": extracted}
    return {"platform": "未知平台", "canonical_domain": host,
            "download_strategy": "browser_only", "params": {}}


def extract_parties(text: str) -> list[str]:
    # 法院签名后、问候语前的人名，尽力而为
    parties = []
    for m in re.finditer(r"】\s*([一-龥]{2,4})[，,]?\s*(?:您好|你好)", text):
        parties.append(m.group(1))
    return parties


def parse(text: str) -> dict:
    text = text.strip()
    links = URL_RE.findall(text)
    has_link = bool(links)

    # 纯链接输入
    is_pure_link = has_link and len(text) < 300 and text.startswith("http")

    result = {
        "type": "纯链接" if is_pure_link else classify(text, has_link),
        "court": "",
        "case_no": "",
        "parties": [],
        "platform": None,
        "download_params": {},
        "raw_links": links,
    }

    if not is_pure_link:
        cm = COURT_RE.search(text) or COURT_INLINE_RE.search(text)
        if cm:
            result["court"] = cm.group(1)
        nm = CASE_NO_RE.search(text)
        if nm:
            result["case_no"] = nm.group(0).strip()
        result["parties"] = extract_parties(text)

    if has_link:
        pf = match_platform(links[0])
        result["platform"] = pf["platform"]
        result["download_strategy"] = pf["download_strategy"]
        result["download_params"] = pf["params"]
        result["canonical_domain"] = pf["canonical_domain"]

    return result


def main():
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
    else:
        text = sys.stdin.read()
    if not text.strip():
        print(json.dumps({"error": "无输入"}, ensure_ascii=False))
        sys.exit(1)
    print(json.dumps(parse(text), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
