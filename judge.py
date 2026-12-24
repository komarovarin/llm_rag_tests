from llm_test import ask
from judge_cases import list_questions


def judge_for_llm(question, reference, answer):
    task = (f'You’re a examiner, here’s the question: {question}, '
            f'here’s the reference: {reference}, here’s the answer: {answer}\n'
            f'For measured quantities (length, temperature, weight, etc.), a value within 2% of the reference is acceptable, and so is the same value in other units. '
            f'Years, dates and counts must match the reference exactly.\n'
            f'Extra details are fine if they’re accurate.\n'
            f'Any incorrect statement, even if it\'s not about what was asked, is a FAIL\n'
            f'First line: one sentence explaining why.\n'
            f'Last line: only the word PASS or FAIL, nothing else')
    reply = ask(task).strip()
    string = reply.splitlines()
    reason = string[0]
    last_lines = string[-1].strip().upper()
    if last_lines == 'PASS' or last_lines == 'FAIL':
        return last_lines, reason
    else:
        return 'UNKNOWN', reason

if __name__ == '__main__':
    coincidences = 0
    unknown = 0
    mistakes = 0
    for number, case in enumerate(list_questions):
        question = case['question']
        reference = case['reference']
        answer = case['answer']
        verdict, reason = judge_for_llm(question, reference, answer)
        expected = case['expected']
        print(f'Number: {number}')
        print(f'Expected: {expected} | Verdict: {verdict}')
        print(f'Question: {question}')
        print(f'Answer: {answer}')
        print(f'Reason: {reason}\n')
        if verdict == expected:
            coincidences += 1
        elif verdict == 'UNKNOWN':
            unknown += 1
        else:
            mistakes += 1

    print(f' It matched {coincidences}, unknown is {unknown}, mistake is {mistakes} out of {len(list_questions)}')