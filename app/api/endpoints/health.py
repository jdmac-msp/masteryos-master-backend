from fastapi import APIRouter
from masteryos_core.utils.api_response import success_response

router = APIRouter()

@router.get("/health")
async def health_check():
    return success_response(
        data={"status": "healthy", "service": "masteryos-backend"},
        message="Service is running"
    )
