from fastapi import APIRouter
from app.services.evaluation_service import evaluation_service

router = APIRouter()

@router.get("/")
def root():
    return {"message": "Examainer API running"}


@router.get("/health")
def health():
    return {"status": "ok"}

@router.post("/evaluate")
def evaluate(
    exam: str,
    module: str,
    task_id: int,
    option_id: int,
    text: str,
):

    return evaluation_service.evaluate_text(
        exam,
        module,
        task_id,
        option_id,
        text,
    )