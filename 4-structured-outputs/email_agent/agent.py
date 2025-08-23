from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field


# ---Define the output schema---
class EmailContent(BaseModel):
    subject: str = Field(description="The subject of the email")
    body: str = Field(description="The body of the email")


# ---Create Email Agent---
root_agent = LlmAgent(
    model="gemini-2.0-flash",
    name="email_agent",
    description="An agent that drafts professional emails based on the user's requirements.",
    instruction="""
    You are a professional email drafting assistant.
    Given the user's requirements, draft a professional email with a clear subject and body.
    Ensure the email is concise, polite, and to the point.
    Always respond in the specified JSON format.
    {
        "subject": "Subject of the email",
        "body": "Body of the email",
    }    
    """,
    output_schema=EmailContent,
    output_key="email",
)
