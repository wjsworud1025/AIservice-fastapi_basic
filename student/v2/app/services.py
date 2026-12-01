import pymysql
from fastapi import HTTPException
from app import crud
from app.schemas import UserCreate
from app.security import hash_password, verify_password


def signup(conn, data: UserCreate) -> int:
    # TODO 6-1: 회원가입
    #   try:
    #       data.password를 hash_password()로 해시 → crud.create_user(conn, ) 호출 → id 반환
    #   except pymysql.err.IntegrityError:      ← phone UNIQUE 위반 = 중복 가입
    #       409, "이미 가입된 휴대폰 번호입니다."
    try:
        return crud.create_user(conn, data.name, data.phone, hash_password(data.password))
    except pymysql.err.IntegrityError:
        conn.rollback()
        raise HTTPException(status_code=409, detail="이미 가입된 휴태폰 번호입니다.")


def check_password(conn, user_id: int, password: str) -> None:
    # TODO 6-2: 본인 확인
    #   ① hashed = crud.get_password_hash(conn, user_id)
    #   ② hashed가 None    → 404, "회원을 찾을 수 없습니다."
    #   ③ verify_password 실패 → 401, "비밀번호가 일치하지 않습니다."
    hashed = crud.get_password_hash(conn, user_id)
    if hashed is None:
        raise HTTPException(status_code=404, detail="회원을 찾을 수 없습니다.")
    if not verify_password(password, hashed):
        raise HTTPException(status_code=401, detail="비밀번호가 일치하지 않습니다.")


def change_password(conn, user_id: int, current_pw: str, new_pw: str) -> None:
    # TODO 6-3: 비밀번호 변경
    #   ① check_password(conn, user_id, current_pw)
    #   ② current_pw == new_pw → 400, "새 비밀번호가 현재 비밀번호와 같습니다."
    #   ③ crud.update_password(conn, user_id, hash_password(new_pw))
    check_password(conn, user_id, current_pw)
    if current_pw == new_pw:
        raise HTTPException(status_code=400, detail="새 비밀번호가 현재 비밀번호와 같습니다.")
    crud.update_password(conn, user_id, hash_password(new_pw))


def withdraw(conn, user_id: int, password: str) -> None:
    # TODO 6-4: 회원 탈퇴 — check_password() → crud.delete_user(conn, )
    check_password(conn, user_id, password)
    crud.delete_user(conn, user_id)
