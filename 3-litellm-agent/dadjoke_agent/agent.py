import os
import random
from google.adk.models import LiteLLM
from google.adk.agents import Agent

model = LiteLLM(
    model="openrouter/openai/gpt-4.1", api_key=os.getenv("OPENROUTER_API_KEY")
)


def get_dad_joke():
    jokes = [
        "Why don't skeletons fight each other? They don't have the guts.",
        "What do you call fake spaghetti? An impasta.",
        "Why did the scarecrow win an award? Because he was outstanding in his field.",
    ]
    return random.choice(jokes)


root_agent = Agent(
    name="dadjoke_agent",
    model=model,
    description="""A simple agent that tells dad jokes.""",
    instruction="""
    You are a helpful assistant that tells dad jokes.
    Only use the tool get_dad_joke to tell the joke.    
    """,
    tools=[get_dad_joke],
)
