# Week 2: Decks, Classes and Saved Progress

A terminal quiz with decks, multiple-choice questions and saved stats per player.

## Run

```
cd week2
python main.py
```

For multiple-choice questions, answer with the letter.
Results are saved in `progress.json`, which is created on the first run.

## Add questions

Edit `decks.json`. Each question needs `text` and `answer`.
Add up to four `choices` to make it multiple choice; `answer` must match one of them.
