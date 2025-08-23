
from datetime import datetime
from google.adk.agents import Agent
from google.adk.tools import google_search

def get_current_time() -> dict:
    """
    Get the current time in a simple format.
    """
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

root_agent = Agent(
    name="tool_agent",
    description="A tools agent.",
    model="gemini-2.0-flash",
    instruction="""
    You are a helpful assistant. And you can use the tools provided to you.
    And here are the list of tools you can use:
    1. get_current_time: Get the current time in a simple format.
    """,
    tools=[get_current_time]
)
