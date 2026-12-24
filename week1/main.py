# Build a quiz game that reads questions
# from a file, asks them one by one, 
# and shows your score at the end.

# read the questions from the file
def read_questions(file_path):
    questions = []
    with open(file_path, 'r') as file:
        for line in file:
            question,answer = line.split('|')
            questions.append((question,answer))
    return questions

# ask the questions one by one
def ask_question(question,answer):
    score = 0
    user_answer = input(f'{question}: ')
    if user_answer.lower().strip() == answer.lower().strip():
        score += 1
    return score

def main():
    questions = read_questions('questions.txt')
    total_score = 0
    for question in questions:
        score = ask_question(question[0],question[1])
        total_score += score
    print(f'Your total score is {total_score}/{len(questions)}')

if __name__ == '__main__':
    main()