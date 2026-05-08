from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.db.health import check_postgres, check_redis
from app.services.ai import generate_marketing_task

router = APIRouter()


class GenerateTaskRequest(BaseModel):
    campaign_name: str = Field(..., min_length=1, examples=["Spring Product Launch"])
    objective: str = Field(..., min_length=1, examples=["Increase qualified demo requests"])
    audience: str = Field(..., min_length=1, examples=["B2B marketing leaders"])


class GenerateTaskResponse(BaseModel):
    task: str


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/ready")
def readiness() -> dict[str, str]:
    return {
        "postgres": check_postgres(),
        "redis": check_redis(),
    }


@router.post("/ai/marketing-task", response_model=GenerateTaskResponse)
async def create_marketing_task(payload: GenerateTaskRequest) -> GenerateTaskResponse:
    task = await generate_marketing_task(
        campaign_name=payload.campaign_name,
        objective=payload.objective,
        audience=payload.audience,
    )
    return GenerateTaskResponse(task=task)

