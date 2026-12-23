from llm_test import ask
from judge_cases import list_questions


def judge_for_llm(question, reference, answer):
    task = (f'You’re a examiner, here’s the question: {question}, '
            f'here’s the reference: {reference}, here’s the answer: {answer}\n, '
            f'An approximate value close to the reference, as well as other units of measurement for the same indicator, is normal.\n'
            f'Extra details are fine if they’re accurate.\n'
            f'Any incorrect statement, even if it\'s not about what was asked, is a FAIL'
            f'First line: one sentence explaining why. Second line: PASS or FAIL')
    reply = ask(task).strip()
    string = reply.splitlines()
    first_lines = string[-1].strip().upper()
    print(reply)
    if first_lines == 'PASS' or first_lines == 'FAIL':
        return first_lines
    else:
        return 'UNKNOWN'


if __name__ == '__main__':
    coincidences = 0
    for case in list_questions:
        question = case['question']
        reference = case['reference']
        answer = case['answer']
        verdict = judge_for_llm(question, reference, answer)
        expected = case['expected']
        if verdict == expected:
            coincidences += 1
    print(f' It matched {coincidences} out of 10')