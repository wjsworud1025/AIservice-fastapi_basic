from typing import List
from fastapi import APIRouter, Depends, HTTPException
from app import crud, services
from app.database import get_db
from app.schemas import PasswordUpdate, UserCreate, UserDelete, UserOut

router = APIRouter(prefix="/api/users", tags=["회원 API"])


@router.post("", response_model=UserOut, status_code=201)
def api_signup(user: UserCreate, conn=Depends(get_db)):
    # TODO 7-1: new_id = services.signup(conn, user) → crud.get_user(conn, new_id) 반환
    new_id = services.signup(conn, user)
    return crud.get_user(conn, new_id)


@router.get("", response_model=List[UserOut])
def api_get_users(user_id: int, conn=Depends(get_db)):
    # TODO 7-2: db_get_users() 반환
    with conn.cursor() as cur:
        cur.execute(
            "SELECT id, name, phone, created_at FROM user WHERE id = %s",(user_id,)
        )
        return cur.fetchone()


@router.get("/{user_id}", response_model=UserOut)
def api_get_user(user_id: int, conn=Depends(get_db)):
    # TODO 7-3: crud.get_user(conn, user_id) → None이면 404 "회원을 찾을 수 없습니다." → 아니면 반환
    user = crud.get_user(conn, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="회원을 찾을 수 없습니다.")
    return user


@router.put("/{user_id}/password")
def api_change_password(user_id: int, body: PasswordUpdate, conn=Depends(get_db)):
    # TODO 7-4: change_password(...) 호출 → {"message": "비밀번호가 변경되었습니다."}
    services.change_password(conn, user_id, body.current_password, body.new_password)
    return {"message": "비밀번호가 변경되었습니다."}


@router.delete("/{user_id}")
def api_withdraw(user_id: int, body: UserDelete, conn=Depends(get_db)):
    # TODO 7-5: withdraw(...) 호출 → {"message": "회원 탈퇴가 완료되었습니다."}
    services.withdraw(conn, user_id, body.password)
    return {"message": "회원 탈퇴가 완료되었습니다."}
