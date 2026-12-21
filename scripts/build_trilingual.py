#!/usr/bin/env python3
"""Build one chapter file per question-answer pair.

Writes chapters/quotes/001.tex … 068.tex and a manifest
chapters/1-quotes.tex that inputs them in order.

Goetsuese and Cantonese are set in mixed script:
content words in hanzi with phonetic ruby, grammatical particles in
raw Siauzy or Jyutcitzi, and spaces between words.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1]
MSC_TEX = BOOK / "chapters" / "1-quotes.tex"
MSC_BACKUP = BOOK / "raw" / "1-quotes-msc.tex"
SIDECAR = BOOK / "raw" / "translations.json"
WU_LEXICON = BOOK / "raw" / "wu-lexicon.json"
OUT_TEX = BOOK / "chapters" / "1-quotes.tex"
QUOTES_DIR = BOOK / "chapters" / "quotes"
MAPPING = Path("/Users/bon/Documents/goetsuese/goetsu-siauzy-mapping/mapping/goetsu-siauzy.json")
JCZ_ROOT = Path("/Users/bon/Documents/jcz/jcz-grand-migration")

sys.path.insert(0, str(JCZ_ROOT))
from jczspec import parse_syllable  # noqa: E402
from jczspec.syllable_seat import to_johab_commit  # noqa: E402

import pycantonese  # noqa: E402


LATEX_ESCAPE = (
    ("\\", r"\textbackslash{}"),
    ("{", r"\{"),
    ("}", r"\}"),
    ("&", r"\&"),
    ("%", r"\%"),
    ("$", r"\$"),
    ("#", r"\#"),
    ("^", r"\textasciicircum{}"),
    ("_", r"\_"),
    ("~", r"\textasciitilde{}"),
)

PUNCT_MAP = {
    ",": "，",
    ".": "。",
    "?": "？",
    "!": "！",
    ":": "：",
    ";": "；",
    "(": "（",
    ")": "）",
}

# Cantonese 虛詞 stay in Jyutcitzi. Longer content words still win.
YUE_FUNCTION = {
    "嘅", "咗", "過", "緊", "住", "咩", "呢", "呀", "喇", "啦", "㗎", "囉",
    "喎", "啩", "咋", "添", "嘛", "啫", "吖", "嘞", "咯", "喺", "哋", "啲",
    "咁", "咪", "唔", "冇", "未", "係", "就", "都", "仲", "再", "亦", "也",
    "而", "同", "定", "即", "之", "畀", "將", "得", "或", "或者", "以及",
    "因為", "所以", "如果", "但係", "不過", "而且", "亦即", "係咪", "同埋",
    "先至", "可唔可以", "有冇",
}

# Compounds missing from the rime word list, plus fused forms that must stay intact.
YUE_CONTENT = {
    "秘密", "中篇", "長篇", "播音體", "播音", "字尾", "吳小字", "差唔多",
    "簡明漢吳辭典", "簡明吳漢辭典", "吳語", "粵語", "漢字", "語法", "構詞法",
    "時間表", "文章", "普通話", "書面語", "學習者", "研究者", "使用者",
    "而家", "定期", "發布", "更多", "最佳化", "落嚟", "試過",
}

YUE_PUNCT = set("，。？！：；、,.!?:;…⋯·—-（）()「」『』《》〈〉“”‘’\"'／/")

HAN_RE = re.compile(r"[\u3400-\u9fff]")
TOKEN_RE = re.compile(
    r"https?://[^\s]+|zh\.[A-Za-z0-9./_-]+|@[A-Za-z0-9_]+|[A-Za-z]+|[0-9]+(?:[.:/-][0-9]+)*|[^\s]"
)


def escape_latex(text: str) -> str:
    for old, new in LATEX_ESCAPE:
        text = text.replace(old, new)
    return text


INITIALS: dict = {}


def load_mapping() -> tuple[dict, dict]:
    data = json.loads(MAPPING.read_text(encoding="utf-8"))
    INITIALS.clear()
    INITIALS.update(data.get("components", {}).get("initials", {}))
    return data["syllables"], data.get("aliases", {})


def strip_tone(token: str) -> str:
    token = token.strip().lower()
    if token.endswith(("-x", "-·")):
        token = token[:-2]
    if token and token[-1] in "-'`<":
        token = token[:-1]
    return token


def lookup_siauzy(token: str, syllables: dict, aliases: dict) -> str | None:
    key = strip_tone(token)
    key = aliases.get(key, key)
    entry = syllables.get(key)
    if entry:
        return entry.get("goetsu") or None
    # Shanghai 嘸 is syllabic m; the mapping stores that glyph as the m initial.
    initial = INITIALS.get(key)
    if initial:
        return initial.get("glyph") or None
    return None


# English words and names, spelled with syllables that have Siauzy glyphs.
# Letter M has no coda syllable, so it uses the m initial glyph.
ENGLISH_NGVEN: list[tuple[str, list[str]]] = [
    ("Avram Noam Chomsky", ["ae", "ve", "r", "a", "mu", "nou", "mu", "tsho", "mu", "si", "ki"]),
    ("Jordan B Peterson", ["jio", "dan", "bi", "pi", "te", "sen"]),
    ("FontCreator", ["fon", "te", "khri", "ei", "te"]),
    ("great again", ["grei", "te", "e", "gen"]),
    ("Lou thei", ["lou", "thei"]),
    ("Mandarin", ["man", "de", "r", "in"]),
    ("iPhone", ["ai", "fon"]),
    ("Google", ["gu", "go"]),
    ("Medium", ["mi", "di", "e", "m"]),
    ("UK", ["yu", "ke"]),
    ("DM", ["di", "e", "m"]),
    ("AI", ["ei", "ai"]),
    ("KMT", ["ke", "e", "m", "ti"]),
    ("CCP", ["si", "si", "pi"]),
]


def english_siauzy_latex(
    original: str,
    ngven: list[str],
    syllables: dict,
    aliases: dict,
    missing: list[str],
    siauzy_inline: bool = False,
) -> str:
    glyphs: list[str] = []
    for tok in ngven:
        glyph = lookup_siauzy(tok, syllables, aliases)
        if not glyph:
            missing.append(tok)
            glyph = tok
        glyphs.append(glyph)
    base = "".join(glyphs)
    # mixedyue turns interchar tokens off, so BMP PUA cannot switch itself.
    if siauzy_inline:
        base = r"\goetsuinline{" + base + "}"
    return r"\ruby{" + base + "}{" + escape_latex(original) + "}"


def replace_english(
    text: str,
    syllables: dict,
    aliases: dict,
    missing: list[str],
    siauzy_inline: bool = False,
) -> str:
    # The MSC source sometimes sets an English word as ruby under Jyutcitzi.
    # Replace that whole unit, then leave the English ruby argument alone.
    for phrase, ngven in ENGLISH_NGVEN:
        text = re.sub(
            r"\\ruby\{(?:\\jc\{[^}]*\})+\}(?:\{" + re.escape(phrase) + r"\})",
            lambda match, phrase=phrase, ngven=ngven: english_siauzy_latex(
                phrase, ngven, syllables, aliases, missing, siauzy_inline
            ),
            text,
            flags=re.I,
        )
    for phrase, ngven in ENGLISH_NGVEN:
        pattern = re.compile(r"(?<![A-Za-z{])" + re.escape(phrase) + r"(?![A-Za-z])", re.I)

        def repl(match: re.Match[str], ngven: list[str] = ngven) -> str:
            return english_siauzy_latex(
                match.group(0), ngven, syllables, aliases, missing, siauzy_inline
            )

        text = pattern.sub(repl, text)
    return text


def siauzy_run(tokens: list[str], syllables: dict, aliases: dict, missing: list[str]) -> str:
    glyphs: list[str] = []
    for tok in tokens:
        glyph = lookup_siauzy(tok, syllables, aliases)
        if glyph:
            glyphs.append(glyph)
        else:
            missing.append(tok)
            glyphs.append(escape_latex(tok))
    return "".join(glyphs)


def jyutping_cluster(jp: str) -> str:
    parses = parse_syllable(jp)
    if not parses:
        return escape_latex(jp)
    return to_johab_commit(parses[0])


def yue_char_jyutping(ch: str) -> str:
    sub = pycantonese.characters_to_jyutping(ch)
    if sub and sub[0][1]:
        return sub[0][1].split()[0]
    return ""


def yue_ruby_word(word: str) -> str:
    bits: list[str] = []
    for ch in word:
        if not HAN_RE.match(ch):
            bits.append(escape_latex(ch))
            continue
        syl = yue_char_jyutping(ch)
        if not syl:
            bits.append(escape_latex(ch))
        else:
            bits.append(r"\ruby{" + escape_latex(ch) + "}{" + jyutping_cluster(syl) + "}")
    return "".join(bits)


def yue_function_word(word: str) -> str:
    syllables = [yue_char_jyutping(ch) for ch in word]
    if not all(syllables):
        return escape_latex(word)
    clusters = "".join(jyutping_cluster(syl) for syl in syllables)
    return clusters


def load_yue_words(texts: list[str]) -> tuple[set[str], int]:
    from pycantonese.data.rime_cantonese import CHARS_TO_JYUTPING

    blob = "\n".join(texts)
    words = set(YUE_FUNCTION) | set(YUE_CONTENT)
    max_len = max(len(w) for w in words)
    function_chars = {w for w in YUE_FUNCTION if len(w) == 1}
    for key in CHARS_TO_JYUTPING:
        if 1 < len(key) <= 6 and key in blob and all(HAN_RE.match(ch) for ch in key):
            # Do not keep a content word that merely prefixes a particle onto another word.
            if key not in YUE_CONTENT and (key[0] in function_chars or key[-1] in function_chars):
                continue
            words.add(key)
            max_len = max(max_len, len(key))
    for key in YUE_CONTENT:
        if key in blob:
            words.add(key)
            max_len = max(max_len, len(key))
    # Keep plural and classifier particles separable.
    for glued in ("你哋", "佢哋", "我哋", "邊啲", "呢啲", "嗰啲", "呢個", "嗰個", "同人", "同學"):
        words.discard(glued)
    return words, max_len


def segment_yue(text: str, words: set[str], max_len: int) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            i += 1
            continue
        if ch in YUE_PUNCT or not HAN_RE.match(ch):
            j = i + 1
            if not HAN_RE.match(ch) and ch not in YUE_PUNCT:
                while j < len(text) and not HAN_RE.match(text[j]) and text[j] not in YUE_PUNCT and not text[j].isspace():
                    j += 1
            out.append(("other", text[i:j]))
            i = j
            continue
        matched = None
        for n in range(min(max_len, len(text) - i), 0, -1):
            span = text[i : i + n]
            if not all(HAN_RE.match(c) for c in span):
                continue
            if span in words:
                matched = span
                break
        if matched is None:
            matched = ch
        kind = "function" if matched in YUE_FUNCTION else "content"
        out.append((kind, matched))
        i += len(matched)
    return out


def cantonese_to_mixed_latex(text: str, words: set[str], max_len: int) -> str:
    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    rendered_paras: list[str] = []
    for para in paragraphs:
        rendered: list[str] = []
        for kind, surface in segment_yue(para, words, max_len):
            if kind == "other":
                piece = escape_latex(surface)
            elif kind == "function":
                piece = yue_function_word(surface)
            else:
                piece = yue_ruby_word(surface)
            if rendered and kind != "other":
                prev = rendered[-1]
                if not prev.endswith(("，", "。", "？", "！", "：", "；", "、", "（", "《", "〈", "「", "『", "／", "/")):
                    rendered.append(" ")
            elif rendered and kind == "other" and surface[:1] not in YUE_PUNCT and not rendered[-1].endswith(("（", "《", "「", "『")):
                rendered.append(" ")
            rendered.append(piece)
        rendered_paras.append("".join(rendered))
    return "\n\n".join(r"\begin{mixedyue}" + p + r"\end{mixedyue}" for p in rendered_paras)


def load_wu_lexicon() -> tuple[set[str], dict[str, str], int]:
    data = json.loads(WU_LEXICON.read_text(encoding="utf-8"))
    function = set(data["function"])
    content = {k.lower(): v for k, v in data["content"].items()}
    max_len = 1
    for key in list(function) + list(content):
        max_len = max(max_len, len(key.split()))
    return function, content, max_len


def tokenize_wu(text: str) -> list[str]:
    tokens: list[str] = []
    for raw in text.replace("\n", " \n ").split():
        if raw == "\n":
            tokens.append("\n")
            continue
        # Keep URLs and @handles intact.
        if raw.startswith(("http://", "https://", "@", "zh.")):
            tokens.append(raw)
            continue
        buf = ""
        for ch in raw:
            if ch in PUNCT_MAP or ch in "，。？！：；、（）「」『』《》":
                if buf:
                    tokens.append(buf)
                    buf = ""
                tokens.append(ch)
            else:
                buf += ch
        if buf:
            tokens.append(buf)
    return tokens


def segment_wu(tokens: list[str], function: set[str], content: dict[str, str], max_len: int) -> list[tuple[str, str, str]]:
    """Return (kind, surface, payload) where kind is content/function/punct/latin/break."""
    out: list[tuple[str, str, str]] = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok == "\n":
            out.append(("break", "\n", ""))
            i += 1
            continue
        if tok in PUNCT_MAP or tok in "，。？！：；、（）「」『』《》":
            out.append(("punct", PUNCT_MAP.get(tok, tok), ""))
            i += 1
            continue
        if re.fullmatch(r"[0-9]+(?:[.:/-][0-9]+)*", tok) or tok.startswith(("http://", "https://", "@", "zh.")) or (
            re.search(r"[A-Z]", tok) and not tok.islower()
        ):
            out.append(("latin", tok, ""))
            i += 1
            continue
        matched = False
        for n in range(min(max_len, len(tokens) - i), 0, -1):
            span = tokens[i : i + n]
            if any(t == "\n" or t in PUNCT_MAP or t in "，。？！：；、（）「」『』《》" for t in span):
                continue
            key = " ".join(strip_tone(t) for t in span)
            if key in function:
                out.append(("function", key, key))
                i += n
                matched = True
                break
            if key in content:
                out.append(("content", key, content[key]))
                i += n
                matched = True
                break
        if matched:
            continue
        key = strip_tone(tok)
        if key in function or key == "zy":
            out.append(("function", key, key))
        elif re.fullmatch(r"[A-Za-z]+", tok):
            out.append(("unknown", key, key))
        else:
            out.append(("latin", tok, ""))
        i += 1
    return out


def wu_content_latex(ngven: str, han: str, syllables: dict, aliases: dict, missing: list[str]) -> str:
    sylls = ngven.split()
    chars = list(han)
    # Latin or mixed labels stay as written.
    if not all(HAN_RE.match(ch) or ch in "en" for ch in chars) and not all(HAN_RE.match(ch) for ch in chars):
        if han == ngven or not any(HAN_RE.match(ch) for ch in chars):
            return escape_latex(han)
    if len(chars) != len(sylls):
        # Fall back to whole-word ruby when alignment is not 1:1.
        glyphs = []
        for tok in sylls:
            glyph = lookup_siauzy(tok, syllables, aliases)
            if not glyph:
                missing.append(tok)
                glyph = tok
            glyphs.append(glyph)
        return r"\ruby{" + escape_latex(han) + "}{" + "".join(glyphs) + "}"
    bits: list[str] = []
    for ch, tok in zip(chars, sylls):
        if not HAN_RE.match(ch):
            bits.append(escape_latex(ch))
            continue
        glyph = lookup_siauzy(tok, syllables, aliases)
        if not glyph:
            missing.append(tok)
            bits.append(escape_latex(ch))
        else:
            bits.append(r"\ruby{" + escape_latex(ch) + "}{" + glyph + "}")
    return "".join(bits)


def wu_to_mixed_latex(
    text: str,
    function: set[str],
    content: dict[str, str],
    max_len: int,
    syllables: dict,
    aliases: dict,
) -> tuple[str, list[str]]:
    missing: list[str] = []
    unknown: list[str] = []
    tokens = tokenize_wu(text)
    segmented = segment_wu(tokens, function, content, max_len)
    paragraphs: list[str] = []
    current: list[str] = []

    def flush_para() -> None:
        if current:
            paragraphs.append("".join(current))
            current.clear()

    for kind, surface, payload in segmented:
        if kind == "break":
            flush_para()
            continue
        piece = ""
        if kind == "punct":
            piece = escape_latex(surface)
        elif kind == "latin":
            piece = escape_latex(surface)
        elif kind == "function":
            piece = siauzy_run(surface.split(), syllables, aliases, missing)
        elif kind == "content":
            piece = wu_content_latex(surface, payload, syllables, aliases, missing)
        else:
            if re.fullmatch(r"[A-Za-z]+", surface) and not lookup_siauzy(surface, syllables, aliases):
                piece = escape_latex(surface)
            else:
                unknown.append(surface)
                piece = siauzy_run(surface.split(), syllables, aliases, missing)
        if current and kind != "punct":
            prev = current[-1]
            if not prev.endswith(("，", "。", "？", "！", "：", "；", "、", "（", "《", "「", "『")):
                current.append(" ")
        current.append(piece)
    flush_para()
    body = "\n\n".join(r"\begin{mixedwu}" + p + r"\end{mixedwu}" for p in paragraphs)
    return body, missing + unknown


def latex_paragraphs(text: str) -> str:
    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    return "\n\n".join(paragraphs)


def _extract_braced(src: str, start: int) -> tuple[str, int]:
    if start >= len(src) or src[start] != "{":
        raise SystemExit(f"Expected braced group at {start}: {src[start:start+40]!r}")
    depth = 0
    for i in range(start, len(src)):
        if src[i] == "{":
            depth += 1
        elif src[i] == "}":
            depth -= 1
            if depth == 0:
                return src[start + 1 : i], i + 1
    raise SystemExit("Unbalanced braces in MSC quote")


def parse_msc_quotes(src: str) -> list[dict]:
    parts = re.split(r"(?=\\chapter\[)", src)
    quotes = []
    for part in parts[1:]:
        if not part.startswith("\\chapter["):
            raise SystemExit(f"Could not parse MSC quote:\n{part[:120]}")
        toc_end = part.find("]{")
        if toc_end < 0:
            raise SystemExit(f"Could not parse MSC quote:\n{part[:120]}")
        toc = part[len("\\chapter[") : toc_end]
        title, after_title = _extract_braced(part, toc_end + 1)
        rest = part[after_title:].lstrip()
        if not rest.startswith("\\qaanswer"):
            raise SystemExit(f"Could not parse MSC quote:\n{part[:120]}")
        brace = rest.find("{")
        answer, _ = _extract_braced(rest, brace)
        quotes.append(
            {
                "toc": toc,
                "title": title,
                "answer": answer.strip(),
            }
        )
    return quotes


def clean_msc(text: str) -> str:
    text = re.sub(r"\\begin\{goetsu\}.*?\\end\{goetsu\}", "", text, flags=re.S)
    return text.strip()


def render_quote(
    n: int,
    msc: dict,
    tr: dict,
    function: set[str],
    content: dict[str, str],
    max_len: int,
    syllables: dict,
    aliases: dict,
    yue_words: set[str],
    yue_max: int,
) -> tuple[str, list[str]]:
    wu_q, miss_q = wu_to_mixed_latex(tr["wu_q"], function, content, max_len, syllables, aliases)
    wu_a, miss_a = wu_to_mixed_latex(tr["wu_a"], function, content, max_len, syllables, aliases)
    yue_q = cantonese_to_mixed_latex(tr["yue_q"], yue_words, yue_max)
    yue_a = cantonese_to_mixed_latex(tr["yue_a"], yue_words, yue_max)
    toc = clean_msc(msc["toc"]).replace("\n", " ")
    title = clean_msc(msc["title"])
    answer = clean_msc(msc["answer"])
    eng_miss: list[str] = []
    title = replace_english(title, syllables, aliases, eng_miss)
    answer = replace_english(answer, syllables, aliases, eng_miss)
    wu_q = replace_english(wu_q, syllables, aliases, eng_miss)
    wu_a = replace_english(wu_a, syllables, aliases, eng_miss)
    yue_q = replace_english(yue_q, syllables, aliases, eng_miss, siauzy_inline=True)
    yue_a = replace_english(yue_a, syllables, aliases, eng_miss, siauzy_inline=True)
    body = f"""\\chapter[{toc}]{{{title}}}
\\qasection{{問}}
\\qalangrun{{qaMsc}}{{原文}}{{
{title}
}}

\\qalangrun{{qaWu}}{{吳語}}{{
{wu_q}
}}

\\qalangrun{{qaYue}}{{粵語}}{{
{yue_q}
}}

\\qasection{{答}}
\\qaspeaker
\\qalangrun{{qaMsc}}{{原文}}{{
{answer}
}}

\\qalangrun{{qaWu}}{{吳語}}{{
{wu_a}
}}

\\qalangrun{{qaYue}}{{粵語}}{{
{yue_a}
}}
\\qaclose
"""
    return body, miss_q + miss_a + eng_miss


def main() -> int:
    if not MSC_BACKUP.exists():
        raise SystemExit(f"Missing MSC source: {MSC_BACKUP}")
    msc_src = MSC_BACKUP.read_text(encoding="utf-8")
    quotes = parse_msc_quotes(msc_src)
    sidecar = json.loads(SIDECAR.read_text(encoding="utf-8"))
    if len(quotes) != 68 or len(sidecar) != 68:
        raise SystemExit(f"Expected 68 quotes, got MSC {len(quotes)} sidecar {len(sidecar)}")
    syllables, aliases = load_mapping()
    function, content, max_len = load_wu_lexicon()
    yue_texts = [tr["yue_q"] + "\n" + tr["yue_a"] for tr in sidecar]
    yue_words, yue_max = load_yue_words(yue_texts)
    missing_all: list[str] = []
    QUOTES_DIR.mkdir(parents=True, exist_ok=True)
    manifest = [
        "% One chapter file per question-answer pair.",
        "% Rebuild: python3 scripts/build_trilingual.py",
        "",
        "\\chapter*{問答語錄}",
        "\\addcontentsline{toc}{chapter}{問答語錄}",
        "",
    ]
    for i, (msc, tr) in enumerate(zip(quotes, sidecar), 1):
        if tr.get("n") != i:
            raise SystemExit(f"Sidecar index mismatch at {i}: {tr.get('n')}")
        body, missing = render_quote(
            i, msc, tr, function, content, max_len, syllables, aliases, yue_words, yue_max
        )
        missing_all.extend(f"{i}:{tok}" for tok in missing)
        name = f"{i:03d}.tex"
        quote_path = QUOTES_DIR / name
        quote_path.write_text(
            f"% Quote {i:03d} of {len(quotes):03d}\n"
            "% Rebuild: python3 scripts/build_trilingual.py\n\n"
            + body,
            encoding="utf-8",
        )
        manifest.append(f"\\input{{chapters/quotes/{name}}}")
    for stale in QUOTES_DIR.glob("*.tex"):
        if stale.name not in {f"{i:03d}.tex" for i in range(1, len(quotes) + 1)}:
            stale.unlink()
    OUT_TEX.write_text("\n".join(manifest) + "\n", encoding="utf-8")
    print(f"Wrote {len(quotes)} chapter files in {QUOTES_DIR}")
    print(f"Wrote {OUT_TEX}")
    unknown = sorted({item.split(':', 1)[1] for item in missing_all})
    if unknown:
        print(f"Unmapped Wu tokens ({len(unknown)}):")
        for item in unknown:
            print(" ", item)
        return 1
    print("All Wu tokens mapped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
