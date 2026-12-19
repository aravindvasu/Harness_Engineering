from google.adk.agents import Agent

from .prompts import INSTRUCTION


def get_color(item: str) -> str:
    """Return the usual color for a supported object."""
    colors = {
        "apple": "red",
        "cloud": "white",
        "grass": "green",
        "lemon": "yellow",
        "ocean": "blue",
        "sky": "blue",
    }
    color = colors.get(item.strip().casefold())
    if color is None:
        return f"I don't know the color for {item!r} yet."
    return color


root_agent = Agent(
    name="color_agent",
    model="gemini-2.5-flash",
    description="Answers with the usual color of an object.",
    instruction=INSTRUCTION,
    tools=[get_color],
)