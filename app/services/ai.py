from openai import AsyncOpenAI

from app.core.config import settings


async def generate_marketing_task(campaign_name: str, objective: str, audience: str) -> str:
    if not settings.openai_api_key:
        return (
            f"Draft a marketing task for '{campaign_name}' focused on '{objective}' "
            f"for the audience '{audience}'. Add OPENAI_API_KEY to enable AI output."
        )

    client = AsyncOpenAI(api_key=settings.openai_api_key)
    response = await client.responses.create(
        model=settings.openai_model,
        input=[
            {
                "role": "system",
                "content": (
                    "You are a senior marketing operations assistant. "
                    "Create clear, actionable marketing tasks for PMG."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Campaign: {campaign_name}\n"
                    f"Objective: {objective}\n"
                    f"Audience: {audience}\n\n"
                    "Return one practical task with owner, deliverable, and success metric."
                ),
            },
        ],
    )
    return response.output_text

