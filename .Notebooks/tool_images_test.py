"""Tool options"""
def speak(phrase: str) -> str:
    """Says the text out loud
    
    Args:
      phrase: the phrase to utter
    """
    pass

def move_straight_ahead(distance_cm: int) -> str:\n",
    """Moves the robot straigt ahead

    Args:
      distance_cm: the distance in centimeters to move
    """
    pass

def move_turn_left(angle_degrees: int) -> str:\n",
    """Moves the robot to the left

    Args:
      angle_degrees: the angle in degrees to turn
    """
    pass

def move_turn_right(angle_degrees: int) -> str:
    """Moves the robot to the right

    Args:
      angle_degrees: the angle in degrees to turn
    """
    pass

def stop(delay_time: int) -> str:
    """Pauses the robot

    Args:
      delay_time: the time in seconds to pause for
    """
    pass

tools = [
    speak, move_straight_ahead, move_turn_left, move_turn_right, stop
]
messages = [
    {"role": "system", "cha
    {"role": "user", "images": [path]}
]
response = chat(model=\"qwen3\", messages=messages, tools=tools, think=False)"
