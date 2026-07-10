from ollama import chat
from ollama import ChatResponse

response: ChatResponse = chat(
    model='gemma4:e4b',
    messages = [
        {
            'role': 'user',
            'content': 'Why is the sky blue?',
        }
    ]
)
print(response.message.content)
