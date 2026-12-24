import json

from models import Deck


# read the decks from the file
def load_decks():
    with open('decks.json', 'r') as file:
        data = json.load(file)
    return [Deck(name, questions) for name, questions in data.items()]


# read everyone's results, creating the file if it is missing
def load_progress():
    try:
        with open('progress.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        save_progress({})
        return {}


def save_progress(progress):
    with open('progress.json', 'w') as file:
        json.dump(progress, file, indent=2)
