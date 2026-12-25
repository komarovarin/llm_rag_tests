from llm_test import ask
question =("How many employees does the company Zelvorit Bubble System have?")


def rag_answer(text, question):
    prompt = (f'Document: {text}\n'
              f'Question: {question}\n'
              f'Answer only based on the document. Don’t make up information.\n'
              f'If there is no answer, write only the phrase “I don\'t know”\n'
              f'Print a short answer. Answer in one short sentence.\n')
    return ask(prompt)

with open('docs/history.txt') as f:
    text = f.read()

if __name__ == '__main__':
    print(rag_answer(text, question))