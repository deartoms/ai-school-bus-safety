"""첫 관리자 계정 생성: python seed_admin.py"""

import bcrypt
from getpass import getpass

from database.db_connection import SessionLocal
from database.orm import init_db
from models.models import User, UserRole

EMAIL = input("관리자 이메일: ").strip()
PASSWORD = getpass("관리자 비밀번호: ")
NAME = input("관리자 이름: ").strip() or "관리자"

if not EMAIL or not PASSWORD:
    raise ValueError("이메일과 비밀번호를 입력하세요.")

if len(PASSWORD) < 8 or len(PASSWORD.encode()) > 72:
    raise ValueError("비밀번호는 8자 이상, UTF-8 기준 72바이트 이하여야 합니다.")

init_db()
db = SessionLocal()

try:
    if db.query(User).filter(User.email == EMAIL).first():
        print("이미 존재합니다:", EMAIL)
    else:
        hashed = bcrypt.hashpw(
            PASSWORD.encode(), bcrypt.gensalt()
        ).decode()

        db.add(
            User(
                email=EMAIL,
                password_hash=hashed,
                name=NAME,
                role=UserRole.ADMIN,
                signup_method="ADMIN",
            )
        )
        db.commit()
        print("관리자 생성 완료:", EMAIL)

except Exception:
    db.rollback()
    raise

finally:
    db.close()
