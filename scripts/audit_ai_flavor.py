#!/usr/bin/env python3
"""Offline scanner for AI-flavored patterns in Taiwan Traditional Chinese drafts.

Hits are candidates for a human audit pass, not a verdict. Quotations, pattern
lists and technical terms produce expected false alarms. Read each hit in
context before editing. Usage: audit_ai_flavor.py <file> [file ...]
Prints one line per hit plus a summary, and exits 1 when a hard ban hits.
"""
import re
import statistics
import sys

HARD_BAN = [
    ("contrast_shell", r"不是[^。！？\n]{1,40}?，?而是"),
    ("contrast_shell", r"不只是[^。！？\n]{1,40}?，?更是"),
    ("contrast_shell", r"不僅[^。！？\n]{1,40}?，?更(是|加)"),
    ("contrast_shell", r"關鍵不在[^。！？\n]{1,30}?，?而在"),
    ("contrast_shell", r"不是[^。！？\n]{1,40}?，?更像是"),
]

PATTERNS = [
    ("signpost_set", r"首先[、，][^。]{0,200}?其次"),
    ("summary_closer", r"(總的來說|綜上所述|總而言之|綜合以上|在未來的道路上)"),
    ("transition_overuse", r"(值得注意的是|值得一提的是|此外|然而)"),
    ("guide_sentence", r"(這意味著|換句話說，這代表|這背後透露的訊息是)"),
    ("depth_pose", r"(說到底|歸根究柢|本質上|真正的問題在於|核心在於)"),
    ("era_hat", r"(在當今[^。]{0,20}的時代|隨著[^。]{0,20}的(快速)?發展|資訊爆炸的社會|瞬息萬變的時代)"),
    ("fake_confession", r"^(說真的|老實說|講白了|其實吧)[，、]"),
    ("preview_narration", r"(廢話不多說|讓我們一起來看看|接下來帶你了解|以下就來一一拆解)"),
    ("inflated_significance", r"(標誌著|奠定基礎|轉捩點|里程碑|不可磨滅|根植於)"),
    ("vague_attribution", r"(業界專家普遍認為|不少使用者表示|有觀點指出|被廣泛認為)"),
    ("stance_vacuum", r"(各有優缺點|因人而異|見仁見智|值得深思的問題)"),
    ("future_formula", r"(未來充滿無限可能|讓我們一起邁向|迎接充滿挑戰的未來)"),
    ("chatbot_residue", r"(希望這對你有幫助|如果需要我調整|以下是修改後的版本|你可以直接複製使用|作為一個 AI)"),
    ("hedge_stack", r"(可能|或許)[^。]{0,12}(潛在地|一定程度上|某種程度上)"),
    ("tool_residue", r"(utm_source=(chatgpt|openai|copilot)|turn0(search|news)\d)"),
    ("placeholder", r"(\[在這裡插入[^\]]*\]|\[產品名稱\]|XX 公司)"),
    ("mainland_term", r"(視頻|軟件|網絡|打印機|鼠標|屏幕)"),
    ("en_ai_word", r"\b(delve|leverage|seamless|pivotal|testament to)\b"),
]

ADVERBS = ["非常", "十分", "極其", "高度", "深刻地", "全面地", "有效地", "持續地"]


def scan(text):
    hits = []
    for name, pat in HARD_BAN:
        for m in re.finditer(pat, text):
            hits.append(("HARD", name, m.group(0)[:60], text.count("\n", 0, m.start()) + 1))
    for name, pat in PATTERNS:
        for m in re.finditer(pat, text, flags=re.M):
            hits.append(("warn", name, m.group(0)[:60], text.count("\n", 0, m.start()) + 1))
    # Dash density: one per 300 chars is the warning line.
    dashes = text.count("——") + text.count("—")
    if len(text) >= 300 and dashes > max(1, len(text) // 300):
        hits.append(("warn", "dash_density", f"{dashes} dashes in {len(text)} chars", 0))
    # Adverb density in a paragraph.
    adv = sum(text.count(a) for a in ADVERBS)
    if len(text) >= 300 and adv >= 6:
        hits.append(("warn", "adverb_density", f"{adv} stacked adverbs", 0))
    # Half width punctuation inside Chinese lines.
    for i, line in enumerate(text.splitlines(), 1):
        if re.search(r"[\u4e00-\u9fff]", line) and re.search(r"[\u4e00-\u9fff][,;:][\u4e00-\u9fff]", line):
            hits.append(("warn", "halfwidth_punct", line.strip()[:60], i))
    # Sentence length uniformity: three or more near equal sentences in a row.
    sents = [s for s in re.split(r"[。！？\n]", text) if len(s.strip()) >= 8]
    run = 0
    for a, b in zip(sents, sents[1:]):
        if abs(len(a) - len(b)) <= 3:
            run += 1
            if run >= 2:
                hits.append(("warn", "uniform_sentence_run", b.strip()[:60], 0))
                run = 0
        else:
            run = 0
    return hits


def main(argv):
    if len(argv) < 2:
        print("usage: audit_ai_flavor.py <file> [file ...]")
        return 2
    hard_total = 0
    for path in argv[1:]:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        hits = scan(text)
        hard = [h for h in hits if h[0] == "HARD"]
        hard_total += len(hard)
        print(f"{path}: {len(text)} chars, {len(hits)} hits, {len(hard)} hard bans")
        for level, name, snippet, line in hits:
            where = f"line {line}" if line else "whole text"
            print(f"  [{level}] {name} ({where}): {snippet}")
        if sents := [len(s) for s in re.split(r'[。！？\n]', text) if len(s.strip()) >= 8]:
            if len(sents) >= 3:
                print(f"  sentence length mean {statistics.mean(sents):.1f}, stdev {statistics.pstdev(sents):.1f}")
    return 1 if hard_total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
