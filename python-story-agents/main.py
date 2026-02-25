import asyncio
import os

from agent_framework import Agent
from agent_framework.azure import AzureAIChatClient


AZURE_AI_PROJECT_ENDPOINT = os.getenv("AZURE_AI_PROJECT_ENDPOINT", "<your-azure-ai-project-endpoint>")
AZURE_AI_API_KEY = os.getenv("AZURE_AI_API_KEY", "<your-azure-ai-api-key>")
AZURE_AI_MODEL_DEPLOYMENT_NAME = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "<your-model-deployment-name>")


async def main():
    user_input = input("Enter a topic or prompt for the short story: ").strip()
    if not user_input:
        user_input = "a brave knight and a mysterious dragon"

    client = AzureAIChatClient(
        endpoint=AZURE_AI_PROJECT_ENDPOINT,
        api_key=AZURE_AI_API_KEY,
        deployment_name=AZURE_AI_MODEL_DEPLOYMENT_NAME,
    )

    writer = Agent(
        client=client,
        name="Writer",
        instructions=(
            "You are a creative short story writer. "
            "Write an engaging short story (around 150-200 words) based on the user's input."
        ),
    )

    reviewer = Agent(
        client=client,
        name="Reviewer",
        instructions=(
            "You are a literary critic. Review the provided short story and output a score from 0 to 100 "
            "based on creativity, coherence, and engagement. "
            "Respond with: Score: <number>\nFeedback: <brief feedback>"
        ),
    )

    print("\n--- Writer Agent ---")
    story = await writer.run(user_input)
    print(story)

    print("\n--- Reviewer Agent ---")
    review = await reviewer.run(f"Please review this story:\n\n{story}")
    print(review)


if __name__ == "__main__":
    asyncio.run(main())
