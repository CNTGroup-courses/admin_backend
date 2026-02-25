from fastapi import APIRouter

from .admins import router as admins_router

router = APIRouter()
router.include_router(admins_router)
