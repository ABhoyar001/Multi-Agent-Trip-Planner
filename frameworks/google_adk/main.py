import asyncio
import sys

from google.genai import types
from pathlib import Path
from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]
sys.path.append(str(BASE_DIR))

# Load .env from the project root
load_dotenv(BASE_DIR / ".env")

import os

print("OPENROUTER =", os.getenv("OPENROUTER_API_KEY"))
print("MODEL      =", os.getenv("MODEL_NAME"))

from frameworks.google_adk.runner import (
    runner,
    session_service,
    APP_NAME,
)

USER_ID = "demo_user"
SESSION_ID = "session_001"


async def initialize():

    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )


async def chat():

    await initialize()

    print("=" * 60)
    print("AI Travel Planner")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:

        query = input("\nYou : ")

        if query.lower() == "exit":
            break

        message = types.Content(
            role="user",
            parts=[types.Part(text=query)],
        )

        async for event in runner.run_async(
            user_id=USER_ID,
            session_id=SESSION_ID,
            new_message=message,
        ):

            if event.is_final_response():

                if event.content and event.content.parts:

                    print(
                        "\nAssistant :",
                        event.content.parts[0].text,
                    )


if __name__ == "__main__":

    asyncio.run(chat())
