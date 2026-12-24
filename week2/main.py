# Quiz app with decks, multiple choice questions
# and saved progress for each player.

from models import QuizSession
from storage import load_decks, load_progress, save_progress


# let the player pick a deck by its number
def choose_deck(decks):
    print()
    for number, deck in enumerate(decks, start=1):
        print(f'{number}. {deck.name}')
    while True:
        choice = input('Choose a deck: ').strip()
        for number, deck in enumerate(decks, start=1):
            if choice == str(number):
                return deck
        print('Please enter a number from the list')


# show attempts and best score for each deck
def show_stats(decks, results):
    print()
    for deck in decks:
        attempts = [r for r in results if r['deck'] == deck.name]
        if attempts:
            best = max(attempts, key=lambda r: r['score'] / r['total'])
            print(f"{deck.name}: {len(attempts)} attempts, best score {best['score']}/{best['total']}")
        else:
            print(f'{deck.name}: not played yet')


def main():
    decks = load_decks()
    progress = load_progress()
    name = input('What is your name? ').strip().lower()
    results = progress.setdefault(name, [])

    while True:
        print('\n1. Play\n2. View my stats\n3. Quit')
        choice = input('Choose an option: ').strip()
        if choice == '1':
            deck = choose_deck(decks)
            result = QuizSession(deck).run()
            print(f"\nYour score is {result['score']}/{result['total']}")
            results.append(result)
            save_progress(progress)
        elif choice == '2':
            show_stats(decks, results)
        elif choice == '3':
            break
        else:
            print('Please enter 1, 2 or 3')


if __name__ == '__main__':
    main()
