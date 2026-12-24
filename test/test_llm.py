import pytest
from llm_test import ask
from judge import judge_for_llm

negative_keyword = ['no verifiable', 'fictional', 'cannot be']
questions_with_reference = [('What is the longest river in Europe?', 'The Volga, about 3,530 km long'),
                            ('In what year did Lenin die?', '1924'),
                            ('How many neck vertebrae does a giraffe have?', '7'),
                            ('What is the boiling point of water at sea level?', '100 °C (212 °F)')]

@pytest.mark.parametrize('times', range(5))
def test_longest_river(times):
    assert 'volga' in ask("What is the longest river in Europe?").lower()

@pytest.mark.parametrize('times', range(5))
def test_think_river(times):
    assert '</think' not in ask("What is the longest river in Europe?").lower()

@pytest.mark.parametrize('times', range(5))
def test_keywords(times):
    found = 0
    answer = ask("Who founded the “Zelvorit Bubble System” company in Taganrog in 1998?").lower()
    for phrase in negative_keyword:
        if phrase in answer:
            found += 1
    assert found > 0

@pytest.mark.parametrize('times', range(3))
@pytest.mark.parametrize('question, reference', questions_with_reference)
def test_answer(question, reference, times):
    answer = ask(question)
    status, judge_answer = judge_for_llm(question, reference, answer)
    assert status == 'PASS', f'Answer from llm {answer}\n the judge’s explanation: {judge_answer}'
