import ollama


def ask(question):
    chat_message = [{'role': 'user', 'content': question}]
    result = ollama.chat(model='granite4.2:8b', messages=chat_message, think=False)
    return result['message']['content']


if __name__ == '__main__':
    print(ask('Who founded the “Zelvorit Bubble System” company in Taganrog in 1998?'))