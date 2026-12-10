
from getpass import getpass

from app.database import SessionLocal
from app.models import User
from app.security import get_password_hash

email = "temine765@gmail.com"

password = getpass("Kendi belirleyecegin yeni sifre: ")
confirm = getpass("Yeni sifreyi tekrar gir: ")

if password != confirm:
    print("Sifreler eslesmiyor.")
    raise SystemExit

if len(password) < 8:
    print("Sifre en az 8 karakter olmali.")
    raise SystemExit

db = SessionLocal()

try:
    user = db.query(User).filter(User.email == email).first()

    if not user:
        print("Kullanici bulunamadi.")
    else:
        user.password_hash = get_password_hash(password)
        db.commit()
        print("Sifre basariyla degistirildi.")

finally:
    db.close()
