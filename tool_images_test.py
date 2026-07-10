from ollama import chat
from ollama import ChatResponse

"""Tool options"""


def speak(phrase: str) -> str:
    """Says the text out loud

    Args:
        phrase: the phrase to utter
    """
    pass


def move_straight_ahead(distance_cm: int):
    """Moves the robot straight ahead

    Args:
        distance_cm: the distance in centimeters to move
    """
    pass


def move_turn_left(angle_degrees: int):
    """Moves the robot to the left

    Args:
        angle_degrees: the angle in degrees to turn
    """
    pass


def move_turn_right(angle_degrees: int):
    """Moves the robot to the right

    Args:
        angle_degrees: the angle in degrees to turn
    """
    pass


def stop(delay_time: int):
    """Pauses the robot

    Args:
        delay_time: the time in seconds to pause for
    """
    pass


tools = [speak, move_straight_ahead, move_turn_left, move_turn_right, stop]

"""Images"""
map_filepath = "tests/Assets/map.png"
live_image_filepath = "tests/Assets/live_image.jpg"

"""Test the LLM with images"""
messages = [
    {
        "role": "user",
        "content": "[SYSTEM]You are a robot that can move around and speak. Your task is to go to the kitchen and say 'Hello, world!'. Find a map attached. Use the tool calls to move around and speak. You can also use the live image to help you navigate.[/SYSTEM]",
        "images": [map_filepath],
    },
    {
        "role": "user",
        "content": "Here is the live image.",
        "images": [live_image_filepath],
    },
]
# messages = [{"role": "user", "content": "Why is the sky blue?"}]
response = chat(model="gemma4:e4b", messages=messages, tools=tools)
print(response.message.thinking)
print(response.message.content)
print(response.message.tool_calls)
