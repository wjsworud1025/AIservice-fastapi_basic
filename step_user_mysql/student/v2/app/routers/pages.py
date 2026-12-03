from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError
from app import crud, services
from app.database import get_db
from app.schemas import PasswordUpdate, UserCreate

router = APIRouter(include_in_schema=False)
templates = Jinja2Templates(directory="templates")

MESSAGES = {
    "signup": "회원가입이 완료되었습니다.",
    "deleted": "회원 탈퇴가 완료되었습니다.",
    "password": "비밀번호가 변경되었습니다.",
}

FIELD_ERRORS = {
    "name": "이름은 1~50자로 입력하세요.",
    "phone": "휴대폰 번호는 010-1234-5678 형식으로 입력하세요.",
    "password": "비밀번호는 8~20자로 입력하세요.",
    "new_password": "새 비밀번호는 8~20자로 입력하세요.",
}


def validation_message(e: ValidationError) -> str:
    """Pydantic 검증 에러 → 화면에 보여줄 한글 메시지 (완성본 제공)"""
    field = e.errors()[0]["loc"][0]
    return FIELD_ERRORS.get(field, "입력값을 확인하세요.")


@router.get("/")
def page_index(request: Request, msg: str = "", conn=Depends(get_db)):
    # TODO 8-1: 회원 목록 화면
    #   templates.TemplateResponse(request, "index.html",
    #       {"users": crud.get_users(conn), "msg": MESSAGES.get(msg, "")})
    return templates.TemplateResponse(request, "index.html",
            {"users": crud.get_users(conn), "msg": MESSAGES.get(msg, "")})


@router.get("/signup")
def page_signup_form(request: Request):
    # TODO 8-2: 회원가입 폼 화면 — signup.html, {"error": "", "form": {}}
    return templates.TemplateResponse(request, "signup.html", {"error": "", "form": {}})


@router.post("/signup")
def page_signup(
    request: Request,
    name: str = Form(...),
    phone: str = Form(...),
    password: str = Form(...),
    conn=Depends(get_db),
):
    form = {"name":name, "phone": phone}
    try:
        services.signup(conn, UserCreate(name=name, phone=phone, password=password))
    except ValidationError as e:
        return templates.TemplateResponse(
            request, "signup.html", {"error":validation_message(e), "form":form}, status_code=400
        )
    except HTTPException as e:
        return templates.TemplateResponse(
            request, "signup.html", {"error":e.detail, "form":form}, status_cod=e
        )
    return RedirectResponse("/?msg=signup", status_code=303)
    # TODO 8-3: 회원가입 처리
    #   ① form = {"name": name, "phone": phone}        ← 에러 시 입력값 유지 (비밀번호 제외)
    #   ② try: services.signup(conn, UserCreate(name=..., phone=..., password=...))
    #        ※ UserCreate(...)를 만들 때 Pydantic 검증이 실행됩니다.
    #   ③ except ValidationError as e:
    #        signup.html 다시 보여주기, error=validation_message(e), status_code=400
    #   ④ except HTTPException as e:   (중복 가입 409)
    #        signup.html 다시 보여주기, error=e.detail, status_code=e.status_code
    #   ⑤ 성공: RedirectResponse("/?msg=signup", status_code=303)
    pass


def render_detail(request: Request, conn, user_id: int, msg: str = "", error: str = "", status_code: int = 200):
    # TODO 8-4: 회원 상세 화면 공통 함수
    #   ① user = crud.get_user(conn, user_id) → None이면 404 HTTPException
    #   ② detail.html, {"user": user, "msg": msg, "error": error}, status_code=status_code
    user = crud.get_user(conn, user_id)
    if user is None:
         raise HTTPException(status_code=404, detail="존재 하지 않는 회원입니다.")
    return templates.TemplateResponse(request, "detail.html",{"user": user,"msg": msg, "error": error},status_code=status_code)


@router.get("/users/{user_id}")
def page_detail(request: Request, user_id: int, msg: str = "", conn=Depends(get_db)):
    # TODO 8-5: render_detail(request, conn, user_id, msg=MESSAGES.get(msg, "")) 반환
    return render_detail(request, conn, user_id,msg=MESSAGES.get(msg, ""))


@router.post("/users/{user_id}/password")
def page_change_password(
    request: Request,
    user_id: int,
    current_password: str = Form(...),
    new_password: str = Form(...),
    conn=Depends(get_db),
):
    # TODO 8-6: 비밀번호 수정 처리
    #   ① try: body = PasswordUpdate(...) → services.change_password(conn, user_id, ...)
    #   ② except ValidationError → render_detail(..., error=validation_message(e), status_code=400)
    #   ③ except HTTPException as e:
    #        404면 그대로 raise / 아니면 render_detail(..., error=e.detail, status_code=e.status_code)
    #   ④ 성공: RedirectResponse(f"/users/{user_id}?msg=password", status_code=303)
    try:
        body = PasswordUpdate(current_password=current_password, new_password=new_password)
        services.change_password(conn, user_id, body.current_password, body.new_password)
    except ValidationError as e:
        return render_detail(request, conn, user_id, error=e.detail, status_code=400)
    except HTTPException as e:
        if e.status_code == 404:
            raise
        render_detail(request, conn, user_id, error=e.detail, status_code=e.status_code)
    return RedirectResponse(f"/users/{user_id}?msg=password", status_code=303)


@router.post("/users/{user_id}/delete")
def page_withdraw(request: Request, user_id: int, password: str = Form(...), conn=Depends(get_db)):
    # TODO 8-7: 회원 탈퇴 처리
    #   ① try: services.withdraw(conn, user_id, password)
    #   ② except HTTPException → 8-6의 ③과 동일
    #   ③ 성공: RedirectResponse("/?msg=deleted", status_code=303)
    try:
        services.withdraw(conn, user_id, password)
    except HTTPException as e:
        if e.status_code == 404:
            raise
        render_detail(request, conn, user_id, error=e.detail, status_code=e.status_code)
    return RedirectResponse("/?msg=deleted", status_code=303)
