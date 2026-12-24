from datetime import datetime

LETTERS = 'ABCD'


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    # check a typed answer, or a letter for multiple choice
    def check(self, answer):
        answer = answer.strip().lower()
        for letter, choice in zip(LETTERS, self.choices):
            if answer == letter.lower():
                answer = choice.lower()
                break
        return answer == self.answer.strip().lower()


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = []
        for q in questions:
            self.questions.append(Question(q['text'], q['answer'], q.get('choices')))


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    # ask every question once and return the result
    def run(self):
        score = 0
        for question in self.deck.questions:
            print(f'\n{question.text}')
            for letter, choice in zip(LETTERS, question.choices):
                print(f'{letter}) {choice}')
            if question.check(input('Your answer: ')):
                print('Correct!')
                score += 1
            else:
                print(f'Wrong, the answer is {question.answer}')
        return {
            'deck': self.deck.name,
            'score': score,
            'total': len(self.deck.questions),
            'date': datetime.now().isoformat(),
        }
