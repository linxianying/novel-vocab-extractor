#!/usr/bin/env python3
"""
Novel Vocabulary Extractor (novel_vocab.py)

Extracts high-frequency, genuinely difficult English words from a novel
(.txt, .md, .epub, .docx, .html) with lemmatization, proper-noun filtering,
tiered everyday-word exclusion, difficulty scoring, and real example sentences
pulled directly from the book.

Zero external dependencies (Python 3.10+ stdlib only).
"""

from __future__ import annotations

import argparse
import csv
import html
import io
import json
import math
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

from lexicon import ADVANCED_SUFFIXES, IRREGULAR_LEMMAS, TIER1_WORDS, TIER2_WORDS

# Words in TIER2 that are still valuable B2 literary study vocabulary in novels
LITERARY_B2_KEEP = frozenset({
    "abyss", "ambivalent", "apprehensive", "austere", "bleak", "clamor", "clandestine",
    "compel", "conceal", "contempt", "deceive", "decree", "deem", "defy", "despair",
    "dismal", "distort", "dreary", "dwell", "dwindle", "elusive", "endure", "ephemeral",
    "erratic", "evade", "exile", "falter", "feeble", "fervent", "fickle", "flinch",
    "forbid", "forlorn", "forsake", "fragile", "frenzy", "futile", "gaunt", "ghastly",
    "gloom", "grim", "grimace", "grotesque", "haughty", "haunt", "heave", "heed",
    "hinder", "hollow", "humble", "imminent", "impetuous", "implore", "incessant",
    "indifferent", "indignant", "inevitable", "inflict", "inherent", "insidious",
    "intricate", "keen", "languid", "linger", "loathe", "loom", "lure", "malice",
    "meager", "melancholy", "menace", "mirth", "mourn", "murky", "mutter", "naive",
    "notorious", "obscure", "obstinate", "ominous", "oppress", "palpable", "parch",
    "pensive", "peril", "perish", "perplex", "persist", "plausible", "plight", "plunge",
    "ponder", "precarious", "prejudice", "profound", "prolong", "prone", "provoke",
    "proximity", "prudent", "quell", "quiver", "ravenous", "reckless", "reckon",
    "relent", "reluctant", "remorse", "render", "reproach", "resent", "resolute",
    "restrain", "reticent", "revere", "rigid", "ruthless", "sardonic", "scorn",
    "scrutiny", "serene", "sever", "shabby", "shatter", "shrewd", "shudder", "sinister",
    "skeptical", "slumber", "smolder", "sneer", "solemn", "solitary", "somber", "soothe",
    "sordid", "spontaneous", "stark", "startle", "steadfast", "stern", "stifle", "strife",
    "strive", "subdue", "subtle", "sullen", "summon", "superficial", "suppress",
    "surrender", "taint", "tedious", "tenacious", "tentative", "thwart", "timid",
    "toil", "torment", "tranquil", "treacherous", "tremor", "trivial", "tumult",
    "turmoil", "uncanny", "undermine", "unprecedented", "unravel", "unwary", "utmost",
    "utter", "vague", "vain", "vanish", "vehement", "venerable", "vengeance", "verge",
    "vicious", "vigor", "vile", "vivid", "void", "vulnerable", "wary", "weary", "whim",
    "wicked", "wield", "wince", "wither", "woe", "wrath", "wretched", "yearn", "yield",
    "zeal",
})

B1_FILTER_SET = TIER1_WORDS
B2_FILTER_SET = (TIER2_WORDS - LITERARY_B2_KEEP) | TIER1_WORDS
C1_FILTER_SET = TIER2_WORDS | TIER1_WORDS

ROMAN_RE = re.compile(r"^[ivxlcdm]+$")
WORD_RE = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*")
ABBREV_RE = re.compile(
    r"\b(Mr|Mrs|Ms|Dr|Prof|Sr|Jr|St|Capt|Col|Gen|Lt|Rev|Hon|Inc|Ltd|vs|etc|e\.g|i\.e)\.",
    re.IGNORECASE,
)

# Common English stopwords / interjections / contraction fragments
EXTRA_STOPWORDS = frozenset({
    "ain", "aren", "couldn", "didn", "doesn", "don", "hadn", "hasn", "haven",
    "isn", "ll", "mightn", "mustn", "needn", "re", "shan", "shouldn", "ve",
    "wasn", "weren", "won", "wouldn", "aye", "nay", "thou", "thee", "thy",
    "thine", "ye", "hath", "doth", "shalt", "wilt", "tis", "twas", "hmm",
    "huh", "aha", "ooh", "ahh", "ugh", "uh", "um", "er", "eh", "oh", "ah",
    "ha", "haha", "hey", "ok", "okay", "mr", "mrs", "ms", "dr", "st", "sir",
    "ma'am", "chapter", "part", "book", "page", "volume", "prologue", "epilogue",
})


class _HTMLTextExtractor(HTMLParser):
    BLOCK_TAGS = {"p", "div", "br", "h1", "h2", "h3", "h4", "h5", "h6", "li", "blockquote", "tr"}
    SKIP_TAGS = {"script", "style", "head", "title", "noscript"}

    def __init__(self) -> None:
        super().__init__()
        self._chunks: list[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in self.SKIP_TAGS:
            self._skip_depth += 1
        elif t in self.BLOCK_TAGS and self._skip_depth == 0:
            self._chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in self.SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
        elif t in self.BLOCK_TAGS and self._skip_depth == 0:
            self._chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self._chunks.append(data)

    def get_text(self) -> str:
        return html.unescape("".join(self._chunks))


def strip_html(raw_html: str) -> str:
    parser = _HTMLTextExtractor()
    parser.feed(raw_html)
    return parser.get_text()


def read_epub(path: Path) -> str:
    """Extract text from an EPUB archive in spine reading order."""
    with zipfile.ZipFile(path, "r") as zf:
        names = set(zf.namelist())
        opf_path = None
        if "META-INF/container.xml" in names:
            root = ET.fromstring(zf.read("META-INF/container.xml"))
            for elem in root.iter():
                if elem.tag.endswith("rootfile") and "full-path" in elem.attrib:
                    opf_path = elem.attrib["full-path"]
                    break

        ordered_files: list[str] = []
        if opf_path and opf_path in names:
            opf_dir = os.path.dirname(opf_path)
            opf_root = ET.fromstring(zf.read(opf_path))
            manifest: dict[str, str] = {}
            for elem in opf_root.iter():
                if elem.tag.endswith("item") and "id" in elem.attrib and "href" in elem.attrib:
                    href = elem.attrib["href"].split("#", 1)[0]
                    full = os.path.normpath(os.path.join(opf_dir, href)).replace("\\", "/")
                    manifest[elem.attrib["id"]] = full
            for elem in opf_root.iter():
                if elem.tag.endswith("itemref") and "idref" in elem.attrib:
                    target = manifest.get(elem.attrib["idref"])
                    if target and target in names:
                        ordered_files.append(target)

        if not ordered_files:
            ordered_files = sorted(
                n for n in names if n.lower().endswith((".xhtml", ".html", ".htm"))
            )

        texts = []
        for fname in ordered_files:
            raw = zf.read(fname).decode("utf-8", errors="replace")
            texts.append(strip_html(raw))
        return "\n\n".join(texts)


def read_docx(path: Path) -> str:
    """Extract paragraph text from a DOCX file."""
    with zipfile.ZipFile(path, "r") as zf:
        xml_bytes = zf.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    paragraphs: list[str] = []
    for p in root.iter():
        if p.tag.endswith("}p") or p.tag == "p":
            runs = [t.text for t in p.iter() if (t.tag.endswith("}t") or t.tag == "t") and t.text]
            if runs:
                paragraphs.append("".join(runs))
    return "\n".join(paragraphs)


def read_novel_text(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".epub":
        return read_epub(path)
    if ext == ".docx":
        return read_docx(path)
    raw_bytes = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            text = raw_bytes.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        text = raw_bytes.decode("utf-8", errors="replace")
    if ext in (".html", ".htm"):
        return strip_html(text)
    return text


def split_sentences(text: str) -> list[str]:
    """Split novel text into clean sentences while protecting common abbreviations."""
    normalized = re.sub(r"\r\n?", "\n", text)
    # Collapse single line wraps inside paragraphs, preserve blank-line paragraph breaks
    normalized = re.sub(r"(?<!\n)\n(?!\n)", " ", normalized)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    if not normalized:
        return []

    sentinel = "\x00"
    protected = ABBREV_RE.sub(lambda m: m.group(0)[:-1] + sentinel, normalized)
    parts = re.split(r'(?<=[.!?])(?:["”’\'\)\]]+)?\s+(?=[A-Z“"‘\'\(])', protected)
    return [p.replace(sentinel, ".").strip() for p in parts if p.strip()]


def lemmatize(word: str) -> str:
    """Rule-based English lemmatizer with irregular verb/noun support."""
    w = word.lower()
    if w in IRREGULAR_LEMMAS:
        return IRREGULAR_LEMMAS[w]
    if len(w) <= 3 or w in TIER2_WORDS:
        return w

    # Plural / 3rd-person singular
    if w.endswith("ies") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith(("ches", "shes", "xes", "zes", "sses")) and len(w) > 5:
        return w[:-2]
    if w.endswith("s") and not w.endswith(("ss", "us", "is", "ous", "ness", "less")):
        base = w[:-1]
        if len(base) >= 3:
            return base

    # Past tense / participle (-ed)
    if w.endswith("ied") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith("ed") and len(w) > 4:
        stem = w[:-2]
        if stem in TIER2_WORDS or stem in LITERARY_B2_KEEP:
            return stem
        if (stem + "e") in TIER2_WORDS or (stem + "e") in LITERARY_B2_KEEP:
            return stem + "e"
        if len(stem) >= 4 and stem[-1] == stem[-2] and stem[-1] not in "lsz":
            return stem[:-1]
        if stem.endswith(("at", "iz", "is", "iv", "ur", "ir", "or", "ac", "ic", "uc", "bl", "pl", "dl", "gl", "tl", "zl", "cl", "fl", "kl", "nc", "rc", "sc", "rg", "ng", "dg", "lg")):
            return stem + "e"
        return stem

    # Present participle / gerund (-ing)
    if w.endswith("ying") and len(w) > 5:
        stem_y = w[:-3]
        if stem_y in TIER2_WORDS:
            return stem_y
    if w.endswith("ing") and len(w) > 5:
        stem = w[:-3]
        if stem in TIER2_WORDS or stem in LITERARY_B2_KEEP:
            return stem
        if (stem + "e") in TIER2_WORDS or (stem + "e") in LITERARY_B2_KEEP:
            return stem + "e"
        if len(stem) >= 4 and stem[-1] == stem[-2] and stem[-1] not in "lsz":
            return stem[:-1]
        if stem.endswith(("at", "iz", "is", "iv", "ur", "ac", "uc", "bl", "pl", "dl", "gl", "tl", "nc", "rc", "sc", "rg", "dg", "v")):
            return stem + "e"
        return stem

    return w


def is_trivial_derivative(lemma: str, filter_set: frozenset[str]) -> bool:
    """Check if a word is a transparent inflection/derivation of a basic filtered word."""
    if lemma in filter_set:
        return True

    # Transparent adverbs (-ly, -ily)
    if lemma.endswith("ily") and len(lemma) > 5 and (lemma[:-3] + "y") in filter_set:
        return True
    if lemma.endswith("ly") and len(lemma) > 4:
        base = lemma[:-2]
        if base in filter_set or (base + "e") in filter_set or (base + "le") in filter_set:
            return True

    # Transparent comparatives/superlatives (-er, -est)
    if lemma.endswith("ier") and len(lemma) > 5 and (lemma[:-3] + "y") in filter_set:
        return True
    if lemma.endswith("iest") and len(lemma) > 6 and (lemma[:-4] + "y") in filter_set:
        return True
    if lemma.endswith("er") and len(lemma) > 4:
        base = lemma[:-2]
        if base in filter_set or (base + "e") in filter_set:
            return True
        if len(base) >= 3 and base[-1] == base[-2] and base[:-1] in filter_set:
            return True
    if lemma.endswith("est") and len(lemma) > 5:
        base = lemma[:-3]
        if base in filter_set or (base + "e") in filter_set:
            return True
        if len(base) >= 3 and base[-1] == base[-2] and base[:-1] in filter_set:
            return True

    # Simple -ness / -ful / -less on Tier-1 core words
    for suf in ("ness", "ful", "less"):
        if lemma.endswith(suf) and len(lemma) > len(suf) + 3:
            base = lemma[: -len(suf)]
            if base in TIER1_WORDS or (base.endswith("i") and (base[:-1] + "y") in TIER1_WORDS):
                return True

    # Simple un- / re- / non- prefix on Tier-1 core words
    for pref in ("un", "non"):
        if lemma.startswith(pref) and len(lemma) > len(pref) + 3:
            if lemma[len(pref) :] in TIER1_WORDS:
                return True

    return False


def estimate_syllables(word: str) -> int:
    w = re.sub(r"e$", "", word.lower())
    groups = re.findall(r"[aeiouy]+", w)
    return max(1, len(groups))


def score_word(lemma: str, count: int) -> tuple[float, float, str]:
    """
    Return (composite_score, difficulty_score_0_to_10, cefr_estimate).
    """
    diff = 4.0
    in_tier2 = lemma in TIER2_WORDS
    in_literary = lemma in LITERARY_B2_KEEP

    if not in_tier2:
        diff += 2.6
    elif in_literary:
        diff += 1.4

    # Word length & syllable complexity
    if len(lemma) >= 11:
        diff += 1.8
    elif len(lemma) >= 8:
        diff += 1.1
    elif len(lemma) >= 6:
        diff += 0.5

    syl = estimate_syllables(lemma)
    if syl >= 4:
        diff += 1.0
    elif syl == 3:
        diff += 0.5

    # Literary / academic suffix bonus
    if any(lemma.endswith(s) for s in ADVANCED_SUFFIXES):
        diff += 0.9

    # Uncommon letter patterns (qu, ph, ch, x, z, y-interior, ae/oe)
    if re.search(r"(qu|ph|x|z|ae|oe|gh)", lemma):
        diff += 0.4

    diff = round(min(10.0, diff), 2)

    if diff >= 8.3:
        cefr = "C2"
    elif diff >= 6.8:
        cefr = "C1"
    elif diff >= 5.2:
        cefr = "B2"
    else:
        cefr = "B1"

    # Composite study-value score: rewards both repeated occurrences and lexical difficulty
    freq_weight = math.log2(count + 1)
    composite = round(freq_weight * (0.55 + diff / 10.0), 3)
    return composite, diff, cefr


@dataclass
class VocabEntry:
    lemma: str
    count: int
    forms: dict[str, int]
    difficulty: float
    score: float
    level: str
    examples: list[str] = field(default_factory=list)


def extract_vocab(
    text: str,
    level: str = "b2",
    min_freq: int = 3,
    top_n: int = 80,
    keep_proper_nouns: bool = False,
    sort_by: str = "score",
    max_examples: int = 2,
) -> tuple[list[VocabEntry], dict[str, int]]:
    filter_map = {
        "b1": B1_FILTER_SET,
        "b2": B2_FILTER_SET,
        "c1": C1_FILTER_SET,
    }
    filter_set = filter_map.get(level.lower(), B2_FILTER_SET)

    sentences = split_sentences(text)
    total_tokens = 0

    # Track surface stats for proper-noun detection
    mid_cap_counts: Counter[str] = Counter()
    mid_lower_counts: Counter[str] = Counter()
    start_cap_counts: Counter[str] = Counter()

    lemma_counts: Counter[str] = Counter()
    lemma_forms: dict[str, Counter[str]] = defaultdict(Counter)
    lemma_sentences: dict[str, list[tuple[int, str, str]]] = defaultdict(list)

    for sent in sentences:
        matches = list(WORD_RE.finditer(sent))
        for idx, m in enumerate(matches):
            raw = m.group(0).replace("’", "'")
            # Skip contractions / possessives / hyphenated noise
            if "'" in raw:
                if raw.lower().endswith("'s"):
                    raw = raw[:-2]
                else:
                    continue
            if "-" in raw:
                continue
            if len(raw) < 4 or not raw.isalpha():
                continue

            lower = raw.lower()
            total_tokens += 1
            if lower in EXTRA_STOPWORDS or ROMAN_RE.match(lower):
                continue

            is_cap = raw[0].isupper() and not raw.isupper()
            # Sentence-initial or right after opening quote
            prefix = sent[: m.start()].rstrip()
            at_start = idx == 0 or prefix.endswith(('"', "“", "'", "‘", ":", "—", "--"))

            if at_start:
                if is_cap:
                    start_cap_counts[lower] += 1
                else:
                    mid_lower_counts[lower] += 1
            else:
                if is_cap:
                    mid_cap_counts[lower] += 1
                else:
                    mid_lower_counts[lower] += 1

            lemma = lemmatize(lower)
            if len(lemma) < 4 or lemma in EXTRA_STOPWORDS:
                continue

            lemma_counts[lemma] += 1
            lemma_forms[lemma][lower] += 1

            # Collect candidate context sentences (keep a bounded pool per lemma)
            if len(lemma_sentences[lemma]) < 12 and 28 <= len(sent) <= 260:
                # Prefer sentences around ~95 characters for clean reading
                ideal_dist = abs(len(sent) - 95)
                lemma_sentences[lemma].append((ideal_dist, sent, raw))

    # Determine probable proper nouns (names of characters / places)
    proper_nouns: set[str] = set()
    if not keep_proper_nouns:
        all_surface = set(mid_cap_counts) | set(mid_lower_counts) | set(start_cap_counts)
        for lower in all_surface:
            mc = mid_cap_counts[lower]
            ml = mid_lower_counts[lower]
            sc = start_cap_counts[lower]
            if mc >= 1 and ml == 0:
                proper_nouns.add(lower)
            elif mc >= 2 and mc / (mc + ml) >= 0.72:
                proper_nouns.add(lower)
            elif sc >= 2 and ml == 0 and mc == 0 and lower not in TIER2_WORDS and lower not in LITERARY_B2_KEEP:
                # Appears only capitalized at sentence starts and never lowercase -> likely a character name
                proper_nouns.add(lower)

    entries: list[VocabEntry] = []
    for lemma, count in lemma_counts.items():
        if count < min_freq:
            continue
        if is_trivial_derivative(lemma, filter_set):
            continue
        # If the majority of surface forms are flagged as proper nouns, skip
        if not keep_proper_nouns:
            pn_hits = sum(c for form, c in lemma_forms[lemma].items() if form in proper_nouns)
            if pn_hits / count >= 0.65:
                continue

        comp_score, diff_score, cefr = score_word(lemma, count)
        # Pick best unique example sentences
        chosen_examples: list[str] = []
        seen_sent: set[str] = set()
        for _, sent, surface in sorted(lemma_sentences[lemma], key=lambda x: x[0]):
            if sent in seen_sent:
                continue
            seen_sent.add(sent)
            highlighted = re.sub(
                rf"\b({re.escape(surface)})\b",
                r"**\1**",
                sent,
                count=1,
                flags=re.IGNORECASE,
            )
            chosen_examples.append(highlighted)
            if len(chosen_examples) >= max_examples:
                break

        entries.append(
            VocabEntry(
                lemma=lemma,
                count=count,
                forms=dict(lemma_forms[lemma].most_common()),
                difficulty=diff_score,
                score=comp_score,
                level=cefr,
                examples=chosen_examples,
            )
        )

    if sort_by == "freq":
        entries.sort(key=lambda e: (-e.count, -e.difficulty, e.lemma))
    elif sort_by == "difficulty":
        entries.sort(key=lambda e: (-e.difficulty, -e.count, e.lemma))
    else:
        entries.sort(key=lambda e: (-e.score, -e.count, e.lemma))

    stats = {
        "sentences": len(sentences),
        "total_words": total_tokens,
        "unique_lemmas": len(lemma_counts),
        "proper_nouns_filtered": len(proper_nouns),
        "matched_difficult_words": len(entries),
    }
    return entries[:top_n], stats


def format_markdown(entries: list[VocabEntry], stats: dict[str, int], title: str) -> str:
    lines = [
        f"# {title} — 高频难词总结",
        "",
        f"- 总词数：约 **{stats['total_words']:,}** 词 · 句子数：**{stats['sentences']:,}**",
        f"- 过滤专有名词（人名/地名）：**{stats['proper_nouns_filtered']}** 个 · 命中高频难词：**{stats['matched_difficult_words']}** 个（展示前 {len(entries)} 个）",
        "",
        "| # | 单词 (词元) | 出现次数 | 难度 | 书中形态 | 原文例句 |",
        "|---:|---|---:|:---:|---|---|",
    ]
    for i, e in enumerate(entries, 1):
        forms_str = ", ".join(f"{k}({v})" for k, v in list(e.forms.items())[:3])
        ex = e.examples[0].replace("|", "\\|") if e.examples else "—"
        lines.append(
            f"| {i} | **{e.lemma}** | {e.count} | `{e.level}` ({e.difficulty}) | {forms_str} | {ex} |"
        )
    return "\n".join(lines) + "\n"


def format_csv(entries: Iterable[VocabEntry]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["word", "count", "level", "difficulty", "forms", "example"])
    for e in entries:
        forms = "; ".join(f"{k}:{v}" for k, v in e.forms.items())
        ex = e.examples[0].replace("**", "") if e.examples else ""
        writer.writerow([e.lemma, e.count, e.level, e.difficulty, forms, ex])
    return buf.getvalue()


def format_anki_tsv(entries: Iterable[VocabEntry]) -> str:
    lines = []
    for e in entries:
        ex_html = (
            re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e.examples[0])
            if e.examples
            else ""
        )
        front = f"{e.lemma} [{e.level}]"
        back = f"频次: {e.count}次<br>{ex_html}"
        lines.append(f"{front}\t{back}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="从英文小说 (.txt/.md/.epub/.docx/.html) 中提取高频难词与原文例句"
    )
    parser.add_argument("input", help="小说文件路径（传 '-' 表示从标准输入读取）")
    parser.add_argument("--level", choices=("b1", "b2", "c1"), default="b2", help="难度门槛 (默认: b2)")
    parser.add_argument("--min-freq", type=int, default=3, help="最低出现次数 (默认: 3)")
    parser.add_argument("--top", type=int, default=80, help="最多输出单词数 (默认: 80)")
    parser.add_argument("--sort", choices=("score", "freq", "difficulty"), default="score", help="排序方式")
    parser.add_argument("--keep-proper-nouns", action="store_true", help="保留专有名词（人名/地名）")
    parser.add_argument("--format", choices=("md", "json", "csv", "anki"), default="md", help="输出格式")
    parser.add_argument("-o", "--output", help="输出文件路径（默认打印到终端）")

    args = parser.parse_args(argv)

    if args.input == "-":
        text = sys.stdin.read()
        title = "Novel Excerpt"
    else:
        path = Path(args.input)
        if not path.is_file():
            print(f"Error: file not found: {path}", file=sys.stderr)
            return 1
        text = read_novel_text(path)
        title = path.stem

    entries, stats = extract_vocab(
        text,
        level=args.level,
        min_freq=args.min_freq,
        top_n=args.top,
        keep_proper_nouns=args.keep_proper_nouns,
        sort_by=args.sort,
    )

    if args.format == "json":
        out = json.dumps(
            {
                "title": title,
                "stats": stats,
                "words": [
                    {
                        "lemma": e.lemma,
                        "count": e.count,
                        "level": e.level,
                        "difficulty": e.difficulty,
                        "score": e.score,
                        "forms": e.forms,
                        "examples": e.examples,
                    }
                    for e in entries
                ],
            },
            ensure_ascii=False,
            indent=2,
        )
    elif args.format == "csv":
        out = format_csv(entries)
    elif args.format == "anki":
        out = format_anki_tsv(entries)
    else:
        out = format_markdown(entries, stats, title)

    if args.output:
        Path(args.output).write_text(out, encoding="utf-8")
        print(f"Wrote {len(entries)} words to {args.output}")
    else:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
