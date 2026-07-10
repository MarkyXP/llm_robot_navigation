from ollama import chat
from ollama import ChatResponse
from pathlib import Path
import base64

"""Images"""
image = Path("tests/Assets/robot_image.png")
assert image.exists(), f"Image file does not exist: {image}"

"""Test the LLM with images"""
messages = [
    {
        "role": "user",
        "content": "Describe this image.",
        "images": [base64.b64encode(image.read_bytes()).decode("utf-8")],
    },
]
# messages = [{"role": "user", "content": "Why is the sky blue?"}]
response: ChatResponse = chat(model="gemma4:e4b", messages=messages)
print(f"{response.message.thinking=}")
print("--------------------------------")
print(f"{response.message.content=}")
print("--------------------------------")
print(f"{response.message.tool_calls=}")
