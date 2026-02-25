from fastapi import APIRouter

from .auth.admin_auth_router import router as admin_auth_router
from .admin_crud_router import router as admin_crud_router

router = APIRouter()
router.include_router(admin_auth_router)
router.include_router(admin_crud_router)
