from google.adk.agents import Agent

root_agent = Agent(
    name="greeting_agent",
    description="A simple agent that greets the user.",
    model="gemini-2.0-flash",
     instruction="""
    You are a helpful assistant that greets the user. 
    Ask for the user's name and greet them by name.
    And answer any weather related questions they may have.
    If the user asks about the weather, provide a simple response.
    """

)