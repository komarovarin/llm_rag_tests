from llm_test import ask
from judge_cases import list_questions


def judge_for_llm(question, reference, answer):
    task = f'You’re a strict examiner, here’s the question: {question}, here’s the reference: {reference}, here’s the answer: {answer}, First line: PASS or FAIL. Second line: one sentence explaining why'
    reply = ask(task).strip()
    string = reply.splitlines()
    first_lines = string[0].strip().upper()
    print(reply)
    if first_lines == 'PASS' or first_lines == 'FAIL':
        return first_lines
    else:
        return 'UNKNOWN'



if __name__ == '__main__':
    question = list_questions[0]['question']
    reference = list_questions[0]['reference']
    answer = list_questions[0]['answer']
    print(judge_for_llm(question, reference, answer))