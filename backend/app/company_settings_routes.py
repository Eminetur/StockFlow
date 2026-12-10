
from typing import Optional

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import CompanySettings

router = APIRouter(
    prefix="/api/settings",
    tags=["Company Settings"]
)


class CompanySettingsUpdate(BaseModel):
    company_name: str = ""
    company_email: Optional[str] = None
    company_phone: Optional[str] = None
    tax_number: Optional[str] = None
    address: Optional[str] = None


@router.get("/company")
def get_company_settings(db: Session = Depends(get_db)):
    settings = db.query(CompanySettings).filter(
        CompanySettings.id == 1
    ).first()

    if not settings:
        settings = CompanySettings(id=1)
        db.add(settings)
        db.commit()
        db.refresh(settings)

    return {
        "id": settings.id,
        "company_name": settings.company_name,
        "company_email": settings.company_email,
        "company_phone": settings.company_phone,
        "tax_number": settings.tax_number,
        "address": settings.address
    }


@router.put("/company")
def update_company_settings(
    data: CompanySettingsUpdate,
    db: Session = Depends(get_db)
):
    settings = db.query(CompanySettings).filter(
        CompanySettings.id == 1
    ).first()

    if not settings:
        settings = CompanySettings(id=1)
        db.add(settings)

    settings.company_name = data.company_name.strip()
    settings.company_email = data.company_email
    settings.company_phone = data.company_phone
    settings.tax_number = data.tax_number
    settings.address = data.address

    db.commit()
    db.refresh(settings)

    return {
        "message": "Şirket bilgileri başarıyla kaydedildi.",
        "id": settings.id,
        "company_name": settings.company_name,
        "company_email": settings.company_email,
        "company_phone": settings.company_phone,
        "tax_number": settings.tax_number,
        "address": settings.address
    }
