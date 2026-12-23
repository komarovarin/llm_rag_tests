import pytest
from llm_test import ask

negative_keyword = ['no verifiable', 'fictional', 'cannot be']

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
