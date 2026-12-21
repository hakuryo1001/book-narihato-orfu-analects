# 成良歐夫語錄 STYLE

Language rules live in [`submodules/goetsuese-siauzy-skills`](submodules/goetsuese-siauzy-skills). Read that pack’s `SKILL.md` first, then apply this file. Local conventions win on glossary, mixed-script layout, Q&A voice, and page colour.

Locality and register: **吳語播音體** written Wu. Peing Q&A voice. Not Shanghai street colloquial, and not Standard Written Chinese with Wu words swapped in.

Leave 原文 and 粵語 wording unchanged. Quote 1 keeps Japanese in the source-language slot.

## Script layers

1. Compose the language first as 播音體 Wu.
2. Spell citation ngven (`q` for entering tone; no surface sandhi). Store that ngven in [`raw/translations.json`](raw/translations.json) as `wu_q` / `wu_a`.
3. Render mixed script inside `mixedwu`:
   - function words as raw Siauzy
   - content words as hanzi with Siauzy furigana: `\ruby{講}{}`
   - Siauzy base with Han ruby: `\ruby{}{弗是}`
   - English words in Siauzy, with the original English as ruby: `\ruby{}{Mandarin}`
   - spaces between words
   - `\wuruby`, `\wupart`, and `\wusiauzy` remain only as compatibility aliases
4. Render 粵語 inside `mixedyue` with ordinary `\ruby` and raw Jyutcitzi. Keep a Wu sentence and a Yue sentence in separate environments. `mixedyue` turns XeTeX interchar tokens off so Jyutcitzi tone marks stay on the seat. English in Siauzy still uses `\ruby{…}{English}` there, with the Siauzy base in the Siauzy face.
5. Source 原文 keeps original wording, except English names that the rebuild spells in Siauzy with the English as ruby.

## 播音體 function words (Siauzy in running text)

Core particles and markers, stored as ngven:

- `gheq` 個, `veq` 勿, `leq` 勒, `zy` 是, `ku` 過
- `peq` 撥, `taeq` 搭, `niq`, `meq` 末, `ze`, `tu`, `zeu`
- `leq he`, `leq laq`, `leq laon`, `veq yeu`, `a veq`, `zy veq zy`
- 播音體 aspect: `tseq`, `li`, `tsy`, `eli`, `tseq li`, `zeq li`, `leq thaq`, `iq thaq`, `leq hu`, `iq hu`, `hu`, `eq`, `chi`, `sheq`

Do not insert 伐 as a yes/no particle. This pack’s dictionaries do not gloss 伐 as a Shanghai question particle. Use `zy veq zy`, 呢 `niq`, or 末 `meq` after lookup.

Pronouns in 播音體 mixed script stay as content words with ruby: 我、儂、伊、阿拉.

## Translation rules

- Faithful to the source argument and tone.
- Wu syntax: 勿／嘸沒／個, topic-comment, resultative 得／勿, no 把／被／嗎 calques.
- Keep shared technical terms.
- Look up content words in [`submodules/goetsuese-siauzy-skills/dictionaries/`](submodules/goetsuese-siauzy-skills/dictionaries/) before coining.
- Do not mix Suzhou 哉 or Ningbo 仔 into 播音體.
- Do not coin unattested forms.

## Page layout

Each quote is one chapter. The page reads:

**問**

1. 原文 — Standard Chinese, or Japanese for quote 1 — black
2. 吳語 — deep blue
3. 粵語 — deep green

**答**

`\qaspeaker` once, then:

1. 原文 — black
2. 吳語 — deep blue
3. 粵語 — deep green

Colour the whole language run, including Han, ruby, Siauzy, and Jyutcitzi. Each question-answer pair is its own chapter file under [`chapters/quotes/`](chapters/quotes/). Rebuild those files and the manifest [`chapters/1-quotes.tex`](chapters/1-quotes.tex) with `python3 scripts/build_trilingual.py`.

## Build

```shell
python3 scripts/render_flag.py
python3 scripts/write_wu_lexicon.py
python3 scripts/build_trilingual.py
xelatex -output-directory=out narihato-orfu-analects.tex
```
