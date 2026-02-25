from fastapi import APIRouter, Depends, HTTPException, Query

from src.app.interfaces.api.admins.auth.admin_auth_deps import require_admin
from src.app.application.admins.admin_crud_service import (
    create_admin,
    get_admin_by_id,
    list_admins,
    update_admin,
    set_admin_password,
    delete_admin,
)
from src.app.interfaces.api.admins.admin_crud_schemas import (
    AdminCreateIn,
    AdminUpdateIn,
    AdminSetPasswordIn,
)

router = APIRouter(prefix="/admins", tags=["admins"])


@router.get("")
def route_list_admins(
    _admin: dict = Depends(require_admin),
    include_inactive: bool = Query(False),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    items = list_admins(include_inactive=include_inactive, limit=limit, offset=offset)
    return {"ok": True, "items": items, "limit": limit, "offset": offset}


@router.get("/{admin_id}")
def route_get_admin(
    admin_id: int,
    _admin: dict = Depends(require_admin),
):
    admin = get_admin_by_id(admin_id)
    if not admin:
        raise HTTPException(status_code=404, detail="admin not found")
    return {"ok": True, "admin": admin}


@router.post("")
def route_create_admin(
    data: AdminCreateIn,
    #_admin: dict = Depends(require_admin),
):
    try:
        admin = create_admin(data.model_dump())
        return {"ok": True, "admin": admin}
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.patch("/{admin_id}")
def route_update_admin(
    admin_id: int,
    data: AdminUpdateIn,
    _admin: dict = Depends(require_admin),
):
    changes = data.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=400, detail="nothing to update")

    try:
        admin = update_admin(admin_id, changes)
        if not admin:
            raise HTTPException(status_code=404, detail="admin not found")
        return {"ok": True, "admin": admin}
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.post("/{admin_id}/set_password")
def route_set_password(
    admin_id: int,
    data: AdminSetPasswordIn,
    _admin: dict = Depends(require_admin),
):
    try:
        ok = set_admin_password(admin_id, data.admin_password)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

    if not ok:
        raise HTTPException(status_code=404, detail="admin not found")
    return {"ok": True}


@router.delete("/{admin_id}")
def route_delete_admin(
    admin_id: int,
    hard: bool = Query(False),
    _admin: dict = Depends(require_admin),
):
    ok = delete_admin(admin_id, hard=hard)
    if not ok:
        raise HTTPException(status_code=404, detail="admin not found")
    return {"ok": True, "hard": hard}
