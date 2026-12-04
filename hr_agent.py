
import asyncio
from dotenv import load_dotenv

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

# Load API key
load_dotenv()

# Create OpenAI model client
model_client = OpenAIChatCompletionClient(
    model="gpt-4o-mini"
)

# Create HR Assistant Agent
agent = AssistantAgent(
    name="hr_assistant",
    model_client=model_client,
    system_message="You are an HR assistant."
)

# Define the task
task = """
Write a 5-line job description for a Junior Python Developer.
Use exactly five numbered bullet points.
"""

# Main asynchronous function
async def main():
    try:
        await Console(agent.run_stream(task=task))
    finally:
        await model_client.close()

# Run the main function
if __name__ == "__main__":
    asyncio.run(main())
