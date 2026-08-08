from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from frameworks.google_adk.agents.travel_planner_agent import root_agent


APP_NAME = "travel_planner"

session_service = InMemorySessionService()

runner = Runner(
    agent=root_agent,
    app_name=APP_NAME,
    session_service=session_service,
)
