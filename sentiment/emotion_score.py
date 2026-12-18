"""Emotion keywords to a mood score and a colour.

A script version of the hackathon notebook (`LLM model/color_print_detail 1.ipynb`),
written in December 2026. Same lexicon format and the same two outputs:

  polarity score   0 (all negative) to 100 (all positive); a word that is not
                   in the lexicon counts as neutral, as in the notebook
  dominant colour  the colour of the emotion category with the most words

Two changes from the notebook, both visible in eval/behaviour_check.py:

  - if no word is found, there is no dominant category (the notebook returned
    the first category in the file, so an unknown word was shown as sadness)
  - a tie between categories is reported as a tie (the notebook picked the one
    listed first in the file)

The lexicon is an Excel or CSV file with the columns of the team's file:
단어 (word), 감정범주 (긍정 or 부정), 감정분류 (emotion category).
It is not included; it was built from a published Korean emotion-word study.

    python sentiment/emotion_score.py lexicon.xlsx "울다, 기쁘다"
"""
from __future__ import annotations

import sys
from collections import Counter
from dataclasses import dataclass

CATEGORY_COLOURS = {
    "슬픔과 애도": (0, 0, 255),
    "지루함과 무료": (210, 180, 140),
    "공포와 불안": (0, 0, 0),
    "기쁨과 행복": (255, 255, 0),
    "자존감과 성취": (128, 0, 128),
    "따뜻함과 감사": (0, 255, 0),
}
OTHER = (128, 128, 128)


@dataclass
class Lexicon:
    polarity: dict[str, str]          # word -> 긍정 or 부정
    categories: dict[str, list[str]]  # word -> emotion categories


def load_lexicon(path: str) -> Lexicon:
    import pandas as pd
    df = pd.read_excel(path) if path.endswith((".xlsx", ".xls")) else pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    polarity, categories = {}, {}
    for row in df.itertuples(index=False):
        word = str(getattr(row, "단어")).strip()
        polarity[word] = str(getattr(row, "감정범주")).strip()
        categories.setdefault(word, [])
        cat = str(getattr(row, "감정분류")).strip()
        if cat not in categories[word]:
            categories[word].append(cat)
    return Lexicon(polarity, categories)


def split_words(text: str) -> list[str]:
    return [w.strip() for w in text.split(",") if w.strip()]


def polarity_score(words: list[str], lex: Lexicon) -> float | None:
    """0 to 100. Unknown words count as neutral. None for an empty input."""
    if not words:
        return None
    pos = sum(lex.polarity.get(w) == "긍정" for w in words)
    neg = sum(lex.polarity.get(w) == "부정" for w in words)
    return (100 * (pos - neg) / len(words) + 100) / 2


def dominant_categories(words: list[str], lex: Lexicon) -> list[str]:
    """Categories with the most words; empty if no word is in the lexicon."""
    counts = Counter(c for w in words for c in lex.categories.get(w, []))
    if not counts:
        return []
    top = max(counts.values())
    return [c for c, n in counts.items() if n == top]


def colour(categories: list[str]) -> tuple[int, int, int] | None:
    if not categories:
        return None
    rgb = [CATEGORY_COLOURS.get(c, OTHER) for c in categories]
    return tuple(sum(ch) // len(rgb) for ch in zip(*rgb))  # blend on a tie


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit('usage: python sentiment/emotion_score.py LEXICON "word, word, ..."')
    lex = load_lexicon(sys.argv[1])
    words = split_words(sys.argv[2])
    unknown = [w for w in words if w not in lex.polarity]
    print("score:", polarity_score(words, lex))
    print("dominant:", dominant_categories(words, lex) or "none (no word found)")
    print("colour:", colour(dominant_categories(words, lex)))
    if unknown:
        print("not in the lexicon (counted as neutral):", ", ".join(unknown))


if __name__ == "__main__":
    main()
