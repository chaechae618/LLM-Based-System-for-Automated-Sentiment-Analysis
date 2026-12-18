<div align="center">

# 🎨 Mood Colour from Emotion Words

### Pick a few emotion words and the diary calendar paints your day: a lexicon score and a colour

<img src="https://img.shields.io/badge/Python-pandas-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python pandas"> <img src="https://img.shields.io/badge/Lexicon-emotion%20words-DB2777?style=for-the-badge" alt="Lexicon emotion words"> <img src="https://img.shields.io/badge/Hackathon-2024-F59E0B?style=for-the-badge" alt="Hackathon 2024">

[Journey](docs/JOURNEY.md)

</div>

| 🎯 Problem | 🛠️ What I built | 📈 Result |
|:--|:--|:--|
| Mood apps ask for free text, which is hard to summarise, or a 1 to 5 rating, which says little | A lexicon scorer: emotion words to a 0 to 100 polarity score, a grey tone and an emotion-family colour, plus a script version that reports what it could not match | Works when users type dictionary forms<br>A behaviour check found **기뻤다, 기뻐서, 좋다** all shown as **sadness** in the original |

| | |
|---|---|
| Context | Hackathon team project, July to August 2024 |
| My role | Team member; this repository holds the scoring and colour notebook. The script version and the behaviour check were added in December 2026 |
| Stack | Python, pandas, matplotlib |

## 📌 Overview

A hackathon prototype for a diary app: the user picks words that describe how they feel, and the app turns them into a mood score from 0 (all negative) to 100 (all positive), a grey tone for that score, and a colour for the dominant emotion (blue for sadness, yellow for joy, green for gratitude and so on).
It works from a Korean emotion-word lexicon in which each word has a polarity and one of several emotion categories.

The repository name and the earlier README described an LLM pipeline (KeyBERT keywords, BERT embeddings, K-means into life areas) with 85 % accuracy.
That code is not here and the number cannot be traced, so this README describes what the repository does contain: a **lexicon lookup**.
A behaviour check of that lookup shows its main weakness: **any word not written exactly as in the lexicon is ignored, and an input with no known word is shown as sadness**.

## 💡 Why this exists

> 🗓️ *Tuesday: 기쁘다, 뿌듯하다. A warm yellow square on the calendar. Wednesday: 기뻤다. A blue one. Nothing sad happened on Wednesday.*

Diary and mental-health apps ask users to describe their mood, but free text is hard to summarise and a single rating says little. **Choosing a few emotion words is easy**, and a lexicon from emotion-word research can map them to a polarity and an emotion family without any training data. A colour is a quick, non-judgemental way to show the result back on a calendar.

Despite the repository name, this is a lexicon pipeline, not an LLM one.

**The question:** does a word list behave sensibly on the words people actually type?

## 🏗️ Architecture

```mermaid
%%{init: {"htmlLabels": false}}%%
flowchart LR
    W(["✍️ 울다, 울상, 기쁘다"]):::input --> L{"📚 Exact lexicon lookup"}:::rule
    L -- "found" --> PC["➕➖ Polarity counts<br/>score 0 to 100"]:::rule
    L -- "found" --> FC["🎭 Emotion family counts"]:::rule
    L -- "not found" --> NM["❔ Reported as no match"]:::warn
    PC --> G["⬜ Grey tone"]:::out
    FC --> COL["🟦🟨 Family colour"]:::out
    classDef input fill:#FFF3E0,stroke:#FB8C00,stroke-width:2px,color:#E65100
    classDef ai fill:#EDE7F6,stroke:#7E57C2,stroke-width:2px,color:#4527A0
    classDef rule fill:#E8F5E9,stroke:#43A047,stroke-width:2px,color:#1B5E20
    classDef store fill:#E3F2FD,stroke:#1E88E5,stroke-width:2px,color:#0D47A1
    classDef out fill:#FCE4EC,stroke:#D81B60,stroke-width:2px,color:#880E4F
    classDef warn fill:#FFEBEE,stroke:#E53935,stroke-width:2px,color:#B71C1C
    classDef hw fill:#ECEFF1,stroke:#546E7A,stroke-width:2px,color:#263238
```

## 🧭 Design decisions

| Decision | Alternative we rejected | Why |
|---|---|---|
| User picks emotion words, separated by commas | Analyse free diary text | A hackathon prototype needs predictable input; free text needs morphological analysis |
| Lexicon from published emotion-word research | Train a classifier | No labelled diaries; a research lexicon is ready and explainable |
| Score = (positive share minus negative share + 100) / 2, unknown words neutral | Positive share only | Mixed or unknown words should pull the score toward the middle |
| One colour per emotion family, the family with the most words wins | Blend all colours | One clear colour reads better on a calendar |

## 🚀 Quick start

    pip install pandas openpyxl matplotlib
    python sentiment/emotion_score.py path/to/lexicon.xlsx "울다, 울상, 기쁘다"
    python eval/behaviour_check.py

The lexicon file (columns 단어, 감정범주, 감정분류) was built by the team from a published Korean emotion-word study and is not included.
The original notebook is in `LLM model/`.

## 📊 Evaluation

There is no labelled set of diaries or mood ratings, so accuracy cannot be measured.
What can be checked is how the rules behave on typical inputs.
`eval/behaviour_check.py` runs the notebook's rule and the script version on a six-word stand-in lexicon with the same structure, sadness listed first as in the team's file:

| Input | Case | Score | Notebook shows | Script shows |
|---|---|---|---|---|
| 울다, 울상, 기쁘다 | clear majority | 33.3 | sadness | sadness |
| 기쁘다, 뿌듯하다 | two positive families, one word each | 100 | joy | tie: joy and pride |
| 기뻤다 | past tense of 기쁘다 | 50 | **sadness** | no match |
| 기뻐서 | connective form of 기쁘다 | 50 | **sadness** | no match |
| 좋다 | common word not in the lexicon | 50 | **sadness** | no match |
| 울다, 좋다, 좋다 | one negative word, two unknown | 33.3 | sadness | sadness |

What this shows:

1. **Exact matching.** Korean verbs and adjectives change form (기쁘다, 기뻤다, 기뻐서), and the lexicon lists the dictionary form, so the lookup only works when the user types that form. A diary sentence would match almost nothing.
2. **Silent default to sadness.** When nothing matches, every family count is zero and the notebook's `max` returns the first family in the file, sadness, so a happy word in the wrong form is displayed in blue. The script returns "no match" instead.
3. **Ties go to file order.** Two families with one word each are decided by their position in the file. The script reports the tie and blends the colours.
4. **Unknown words dilute the score.** They count as neutral, so one negative word with two unknown words scores 33 rather than 0; whether that is right depends on the app, but the user is now told which words were not found.

## 🔭 What came next

1. Normalise input with a Korean morphological analyser (for example Kiwi or Okt) so that 기뻤다 and 기뻐서 map to 기쁘다.
2. Offer the words as choices from the lexicon instead of free typing, which removes the matching problem for the keyword version.
3. For free diary text, compare the lexicon with a pretrained Korean sentiment model on a small hand-labelled set, which is the evaluation the original 85 % claim would have needed.

## 🗂️ Repository layout

| Path | Contents |
|---|---|
| `LLM model/color_print_detail 1.ipynb` | Original hackathon notebook: polarity score with grey tone, dominant family with colour |
| `sentiment/emotion_score.py` | Script version with the two fixes (no-match and ties) |
| `eval/behaviour_check.py` | Rule behaviour on typical inputs, and its result file |
| `docs/JOURNEY.md` | How the prototype developed |

## 🧠 What I learned

A lexicon method is only as good as its matching, and in Korean matching means morphology.
A default branch that never fires in a demo (no word found) decided what a real user would see most often.
