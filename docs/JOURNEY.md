# How the mood colour prototype developed

| Stage | Question | Outcome | Next decision |
|---|---|---|---|
| 1. Idea (July 2024) | How can a diary app show mood at a glance? | Emotion words in, a score and a colour out | Find a word list |
| 2. Lexicon | Where do polarity and emotion families come from? | A Korean emotion-word study, turned into a table of word, polarity and family | Score the words |
| 3. Score | How to combine several words? | Positive minus negative share, unknown words neutral, mapped to a grey tone | Add emotion colour |
| 4. Colour (August 2024) | Which emotion dominates? | Most frequent family, one colour per family | Demo |
| 5. Review (December 2026) | What does it do on real input? | Exact matching misses inflected forms; no match shows sadness; ties go to file order | Script version with explicit no-match and ties |

## 1. The idea

During the hackathon the team wanted a light way for a diary app to reflect mood back to the user.
Asking for a few emotion words was simpler and more reliable than analysing a whole entry, and a colour per day could fill a calendar.

## 2. The lexicon

Emotion-word research in Korean provides lists of words with a polarity and an emotion family.
The team turned one into a spreadsheet with three columns, which gave an explainable mapping without training data.

## 3. Scoring

The score averages polarity over the chosen words, with words not in the list treated as neutral, and is shown as a grey tone from black (negative) to white (positive).

## 4. Colour

A second cell counts the chosen words per emotion family and shows the colour of the largest family.
In the demo, typed words were always dictionary forms from the list, so every input matched.

## 5. Looking back

For this write-up I ran both rules on inputs a real user would type.
Korean words change form, so 기뻤다 (was glad) does not match 기쁘다, and when nothing matches the family counts are all zero and Python's `max` returns the first family in the file, sadness.
A happy entry in past tense is therefore shown in blue.
The script version reports "no match" and ties explicitly; the real fix is morphological normalisation before lookup, or letting users pick from the list.
The earlier README described a BERT and LLM pipeline that this repository never contained; the description now matches the code.
