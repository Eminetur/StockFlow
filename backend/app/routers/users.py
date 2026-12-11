
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserUpdate, UserResponse
from app.routers.auth import require_admin

router = APIRouter(prefix="/api/users", tags=["Users"])
password_hash = PasswordHash.recommended()


# ==========================================
# GET ALL USERS
# ==========================================

@router.get("/", response_model=list[UserResponse])
def get_users(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    return db.query(User).order_by(User.id.desc()).all()


# ==========================================
# CREATE USER
# ==========================================

@router.post("/", response_model=UserResponse, status_code=201)
def create_user(
    data: UserCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(
            status_code=400,
            detail="Bu e-posta kayıtlı."
        )

    if data.role not in ["admin", "manager", "employee"]:
        raise HTTPException(status_code=400, detail="Geçersiz rol.")

    if data.status not in ["active", "inactive"]:
        raise HTTPException(status_code=400, detail="Geçersiz durum.")

    user = User(
        name=data.name,
        email=data.email,
        phone=data.phone,
        password_hash=password_hash.hash(data.password),
        role=data.role,
        status=data.status
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


# ==========================================
# UPDATE USER
# ==========================================

@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    data: UserUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Kullanıcı bulunamadı.")

    changes = data.model_dump(exclude_unset=True)

    if user.id == admin.id:
        if changes.get("role", user.role) != "admin":
            raise HTTPException(
                status_code=400,
                detail="Kendi yönetici yetkinizi kaldıramazsınız."
            )

        if changes.get("status", user.status) != "active":
            raise HTTPException(
                status_code=400,
                detail="Kendi hesabınızı pasif yapamazsınız."
            )

    if "email" in changes:
        existing = db.query(User).filter(
            User.email == changes["email"],
            User.id != user_id
        ).first()

        if existing:
            raise HTTPException(
                status_code=400,
                detail="E-posta zaten kayıtlı."
            )

    if "role" in changes and changes["role"] not in [
        "admin", "manager", "employee"
    ]:
        raise HTTPException(status_code=400, detail="Geçersiz rol.")

    if "status" in changes and changes["status"] not in [
        "active", "inactive"
    ]:
        raise HTTPException(status_code=400, detail="Geçersiz durum.")

    for key, value in changes.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)

    return user


# ==========================================
# DELETE USER
# ==========================================

@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    if user_id == admin.id:
        raise HTTPException(
            status_code=400,
            detail="Kendi hesabınızı silemezsiniz."
        )

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Kullanıcı bulunamadı.")

    db.delete(user)
    db.commit()

    return {"message": "Kullanıcı silindi."}
