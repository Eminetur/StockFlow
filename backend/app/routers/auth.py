
from datetime import datetime, timezone
from uuid import uuid4

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
    Request
)
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from sqlalchemy.orm import Session
import jwt

from app.database import get_db
from app.models import User, UserSession
from app.security import (
    verify_password,
    create_access_token,
    decode_access_token,
    get_password_hash,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

security = HTTPBearer()


class LoginRequest(BaseModel):
    email: str
    password: str


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str


def get_token_payload(token: str):
    try:
        return decode_access_token(token)
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Oturum geçersiz veya süresi dolmuş."
        )


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    payload = get_token_payload(credentials.credentials)

    user_id = payload.get("sub")
    token_jti = payload.get("jti")

    if not user_id or not token_jti:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Geçersiz oturum."
        )

    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Geçersiz kullanıcı bilgisi."
        )

    session = db.query(UserSession).filter(
        UserSession.token_jti == token_jti,
        UserSession.user_id == user_id,
        UserSession.revoked_at.is_(None),
        UserSession.expires_at > datetime.now(timezone.utc)
    ).first()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Oturum kapatılmış veya süresi dolmuş."
        )

    user = db.query(User).filter(User.id == user_id).first()

    if not user or user.status != "active":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Kullanıcı bulunamadı veya hesabı pasif."
        )

    return user


def get_current_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    payload = get_token_payload(credentials.credentials)

    token_jti = payload.get("jti")

    if not token_jti:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Oturum bilgisi bulunamadı."
        )

    return token_jti


# ==========================================
# LOGIN
# ==========================================

@router.post("/login")
def login(
    data: LoginRequest,
    request: Request,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == data.email).first()

    if not user or not user.password_hash:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-posta veya şifre hatalı."
        )

    if not verify_password(data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-posta veya şifre hatalı."
        )

    if user.status != "active":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Hesabınız pasif durumda. Yöneticiyle iletişime geçin."
        )

    now = datetime.now(timezone.utc)
    token_jti = str(uuid4())

    expires_at = now.replace(microsecond=0)
    from datetime import timedelta
    expires_at = now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    user_agent = request.headers.get("user-agent", "Bilinmeyen cihaz")
    ip_address = request.client.host if request.client else None

    device_name = user_agent[:150]

    access_token = create_access_token({
        "sub": str(user.id),
        "role": user.role,
        "jti": token_jti
    })

    user.last_login = now

    new_session = UserSession(
        user_id=user.id,
        token_jti=token_jti,
        device_name=device_name,
        user_agent=user_agent[:500],
        ip_address=ip_address,
        expires_at=expires_at
    )

    db.add(new_session)
    db.commit()

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role,
            "status": user.status
        }
    }


# ==========================================
# ACTIVE SESSIONS
# ==========================================

@router.get("/sessions")
def get_sessions(
    current_user: User = Depends(get_current_user),
    current_jti: str = Depends(get_current_token),
    db: Session = Depends(get_db)
):
    now = datetime.now(timezone.utc)

    sessions = db.query(UserSession).filter(
        UserSession.user_id == current_user.id,
        UserSession.revoked_at.is_(None),
        UserSession.expires_at > now
    ).order_by(UserSession.created_at.desc()).all()

    return [
        {
            "id": session.id,
            "device_name": session.device_name or "Bilinmeyen cihaz",
            "ip_address": session.ip_address,
            "created_at": session.created_at.isoformat() if session.created_at else None,
            "expires_at": session.expires_at.isoformat(),
            "is_current": session.token_jti == current_jti
        }
        for session in sessions
    ]
# ==========================================
# ROLE-BASED AUTHORIZATION
# ==========================================

def require_admin(
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bu işlem için yönetici yetkisi gerekiyor."
        )

    return current_user


def require_manager(
    current_user: User = Depends(get_current_user)
):
    if current_user.role not in ["admin", "manager"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bu işlem için yönetici veya müdür yetkisi gerekiyor."
        )

    return current_user

# ==========================================
# REVOKE ONE SESSION
# ==========================================

@router.delete("/sessions/{session_id}")
def revoke_session(
    session_id: int,
    current_user: User = Depends(get_current_user),
    current_jti: str = Depends(get_current_token),
    db: Session = Depends(get_db)
):
    session = db.query(UserSession).filter(
        UserSession.id == session_id,
        UserSession.user_id == current_user.id,
        UserSession.revoked_at.is_(None)
    ).first()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aktif oturum bulunamadı."
        )

    if session.token_jti == current_jti:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mevcut oturumunuzu buradan kapatamazsınız. Çıkış yapın."
        )

    session.revoked_at = datetime.now(timezone.utc)
    db.commit()

    return {"message": "Seçilen cihazın oturumu kapatıldı."}


# ==========================================
# REVOKE OTHER SESSIONS
# ==========================================

@router.post("/sessions/revoke-others")
def revoke_other_sessions(
    current_user: User = Depends(get_current_user),
    current_jti: str = Depends(get_current_token),
    db: Session = Depends(get_db)
):
    sessions = db.query(UserSession).filter(
        UserSession.user_id == current_user.id,
        UserSession.token_jti != current_jti,
        UserSession.revoked_at.is_(None)
    ).all()

    now = datetime.now(timezone.utc)

    for session in sessions:
        session.revoked_at = now

    db.commit()

    return {
        "message": "Diğer cihazlardaki oturumlar kapatıldı.",
        "closed_sessions": len(sessions)
    }


# ==========================================
# LOGOUT
# ==========================================

@router.post("/logout")
def logout(
    current_user: User = Depends(get_current_user),
    current_jti: str = Depends(get_current_token),
    db: Session = Depends(get_db)
):
    session = db.query(UserSession).filter(
        UserSession.token_jti == current_jti,
        UserSession.user_id == current_user.id,
        UserSession.revoked_at.is_(None)
    ).first()

    if session:
        session.revoked_at = datetime.now(timezone.utc)
        db.commit()

    return {"message": "Oturum başarıyla kapatıldı."}


# ==========================================
# CHANGE PASSWORD
# ==========================================

@router.post("/change-password")
def change_password(
    data: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not current_user.password_hash:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Kullanıcının mevcut şifresi tanımlı değil."
        )

    if not verify_password(data.current_password, current_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mevcut şifreniz hatalı."
        )

    if len(data.new_password) < 8:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Yeni şifre en az 8 karakter olmalıdır."
        )

    if data.current_password == data.new_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Yeni şifreniz mevcut şifrenizden farklı olmalıdır."
        )

    current_user.password_hash = get_password_hash(data.new_password)

    db.commit()

    return {
        "message": "Şifreniz başarıyla değiştirildi."
    }
