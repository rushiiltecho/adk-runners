
import os
import asyncio
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.adk.agents import LlmAgent as Agent
from google.genai import types

os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "1"
os.environ["GOOGLE_CLOUD_PROJECT"] = "techolution-agentspace"
os.environ["GOOGLE_CLOUD_LOCATION"] = "us-central1"

def add_numbers(a: float, b: float) -> str:
    """Return the sum of two numbers as a string."""
    return str(a + b)

root_agent = Agent(
    name="addition_agent",
    model="gemini-2.0-flash-001",        
    description="Adds two numbers using add_numbers tool.",
    instruction="When given two numbers, call add_numbers(a, b) and return the sum.",
    tools=[add_numbers]
)

APP_NAME = "addition_app"
USER_ID = "test_user"
SESSION_ID = "session_test"

session_service = InMemorySessionService()
async def setup():
    await session_service.create_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
    )
asyncio.run(setup())

runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)

def run_addition_agent(prompt: str) -> str:
    content = types.Content(role="user", parts=[types.Part(text=prompt)])
    for event in runner.run(user_id=USER_ID, session_id=SESSION_ID, new_message=content):
        if event.is_final_response() and event.content and event.content.parts:
            return event.content.parts[0].text
    return "No response."

if __name__ == "__main__":
    result = run_addition_agent("Add 14 and 23")
    print("Agent response:", result)
