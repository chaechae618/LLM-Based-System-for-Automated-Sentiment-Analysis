"""What the notebook's scoring does on typical inputs, next to the script version.

The real lexicon is not in the repository, so this uses a six-word stand-in
with the same columns. The point is the behaviour of the rules, not the words.

    python eval/behaviour_check.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sentiment"))
from emotion_score import Lexicon, colour, dominant_categories, polarity_score, split_words  # noqa: E402

ROWS = [  # word, polarity, category; the first category listed is sadness, as in the team's file
    ("울다", "부정", "슬픔과 애도"),
    ("울상", "부정", "슬픔과 애도"),
    ("불안하다", "부정", "공포와 불안"),
    ("기쁘다", "긍정", "기쁨과 행복"),
    ("뿌듯하다", "긍정", "자존감과 성취"),
    ("고맙다", "긍정", "따뜻함과 감사"),
]
LEX = Lexicon({w: p for w, p, _ in ROWS}, {w: [c] for w, _, c in ROWS})
FILE_ORDER = list(dict.fromkeys(c for _, _, c in ROWS))


def notebook_dominant(words):
    """The notebook's rule: count per category, max() over the file order."""
    counts = {c: 0 for c in FILE_ORDER}
    for w in words:
        for c in LEX.categories.get(w, []):
            counts[c] += 1
    return max(counts, key=counts.get)


CASES = [
    ("울다, 울상, 기쁘다", "clear majority"),
    ("기쁘다, 뿌듯하다", "two positive categories, one word each"),
    ("기뻤다", "past tense of 기쁘다"),
    ("기뻐서", "connective form of 기쁘다"),
    ("좋다", "common word not in the lexicon"),
    ("울다, 좋다, 좋다", "one negative word, two unknown"),
]

print(f"{'input':<22}{'case':<42}{'score':>7}  {'notebook shows':<16}{'script shows'}")
for text, label in CASES:
    words = split_words(text)
    score = polarity_score(words, LEX)
    nb = notebook_dominant(words)
    sc = dominant_categories(words, LEX)
    print(f"{text:<22}{label:<42}{score:>7.1f}  {nb:<16}{' / '.join(sc) or 'none'} {colour(sc) or ''}")
