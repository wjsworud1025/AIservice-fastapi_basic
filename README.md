# 3-2 FastAPI 요청·응답

FastAPI의 웹 요청 처리부터 데이터 검증, MySQL 연동, ORM, 인증과 동시성까지 단계별로 학습하는 실습 저장소입니다. 예제 코드를 읽고 TODO를 완성한 뒤 API 문서, 브라우저, 테스트와 데이터베이스에서 결과를 확인합니다.

## 요청 본문이 응답으로 돌아오기까지

[상품 등록 예제](step_pydantic/main.py)에서 `POST /items/`는 요청을 Pydantic의 `Item`으로 읽고 메모리 목록에 추가한 뒤 JSON을 반환합니다. 아래는 코드에서 확인할 수 있는 요청과 예상 응답입니다.

| 요청 본문 | 예상 응답 |
|---|---|
| `{"name":"펜","price":1200}` | `{"item":{"name":"펜","price":1200.0,"is_offer":null}}` |

`price`에 숫자로 변환할 수 없는 문자열을 넣으면 요청 검증 단계에서 422 응답을 받습니다. 아래 단계표에는 수업 예제와 학생용 TODO가 함께 있습니다. DB에 저장한 결과까지 확인하려면 다음 단계인 메모 앱을 참고하세요.

## 학습 단계와 결과

| 순서 | 폴더 | 학습 과정 | 확인할 결과 |
| --- | --- | --- | --- |
| 1 | [`step_start`](step_start) | FastAPI 앱과 라우트, Jinja2 템플릿을 살펴봅니다. | `/`에서 HTML, `/about`에서 JSON, `/docs`에서 API 문서를 확인합니다. |
| 2 | [`step_routing`](step_routing) | 경로·쿼리 매개변수와 HTTP 메서드 예제를 읽고 직접 작성합니다. | 요청 주소와 메서드에 따른 응답을 확인합니다. 코드가 주석 처리된 실습 자료입니다. |
| 3 | [`step_pydantic`](step_pydantic) | Pydantic 모델과 요청 본문 검증을 학습하고 [실무 과제](step_pydantic/Pydantic_실무과제_학생용.md)를 풉니다. | 상품 요청의 JSON 응답과 잘못된 입력에 대한 검증 결과를 확인합니다. |
| 4 | [`step_user_mysql`](step_user_mysql) | PyMySQL, SQL, bcrypt, HTML과 JSON API를 이용해 회원 관리를 학습합니다. v1과 분리된 v2 구조를 비교합니다. | 가입·목록·상세·비밀번호 변경·탈퇴를 브라우저와 [Postman 컬렉션](step_user_mysql/postman/회원관리_API.postman_collection.json), MySQL에서 확인합니다. |
| 5 | [`product_v1/product_v1`](product_v1/product_v1) | 회원 관리 패턴을 상품 재고 관리에 적용합니다. 학생용과 강사용 코드를 비교합니다. | 상품 등록과 조회, 가격·재고 변경을 확인합니다. |
| 6 | [`step_orm_basic`](step_orm_basic) | SQLAlchemy 모델과 테이블 생성, `Depends`, 세션, 조회, 상품 실습을 순서대로 진행합니다. | 생성된 테이블과 조회 결과를 MySQL에서 확인합니다. |
| 7 | [`step_auth`](step_auth) | 인코딩과 해시, Basic 인증, JWT, 세션을 익히고 메모 API를 완성합니다. | 각 단계의 테스트와 인증 성공·실패 응답을 확인합니다. |
| 8 | [`step_thread`](step_thread) | 쓰레드, 경쟁 상태와 Lock, GIL, 스레드 풀, Queue, FastAPI를 실습합니다. | 실행 결과를 비교하고 한정 수량 주문 과제를 확인합니다. |

단계는 추천 순서이며, `student` 및 `step_auth`의 실습 파일에는 직접 작성할 TODO가 있습니다. 주석에 TODO가 남아 있어도 일부는 이미 작성되어 있을 수 있으므로 실제 코드와 교안을 함께 확인하세요.

## 인증 실습: Basic과 JWT

### HTTP Basic 인증

[`02_basic_auth/main.py`](step_auth/02_basic_auth/main.py)에서 `HTTPBasic`과 `Depends`로 요청의 아이디·비밀번호를 확인합니다. `/public`은 인증 없이 접근하고, `/users/me`는 인증에 성공하면 사용자 이름을 반환합니다. 인증 정보가 없거나 틀리면 401을 반환하며 `WWW-Authenticate: Basic`은 브라우저에 인증 방식을 알려줍니다. Basic 인증은 매 요청에 인증 정보를 보내므로 HTTPS가 필요합니다.

### JWT 구조와 검증

[`03_jwt_basics/main.py`](step_auth/03_jwt_basics/main.py)에서 토큰의 `header`, `payload`, `signature`를 살펴보고 정상·만료·위조 토큰을 검증합니다. Payload에는 사용자와 권한 같은 정보를 담지만, 서명된 JWT의 내용은 누구나 읽을 수 있으므로 비밀번호 같은 민감한 정보를 넣지 않습니다. Payload를 바꾸면 서명이 일치하지 않아 검증에 실패합니다. 만료 예외는 `InvalidTokenError`의 하위 예외이므로 먼저 처리합니다.

Postman에서 확인할 때는 프로젝트 루트 기준으로 다음 명령을 실행합니다. 가상환경에 [`step_auth/requirements.txt`](step_auth/requirements.txt)의 패키지를 설치해야 합니다.

```powershell
cd step_auth/03_jwt_basics
python -m uvicorn postman_server:app --reload
```

Postman에서 `GET`을 선택하고 주소를 URL 칸에 입력합니다. 요청 본문은 `none`으로 두며, `token`과 `forged`는 각 응답에서 복사한 값으로 바꿉니다.

| 순서 | 요청 | 확인할 결과 |
| --- | --- | --- |
| 1 | `http://127.0.0.1:8000/token?sub=alice&role=user` | 토큰 발급. 기본 유효시간은 60초입니다. |
| 2 | `http://127.0.0.1:8000/split?token=토큰` | `header`, `payload`, `signature` 확인 |
| 3 | `http://127.0.0.1:8000/check?token=토큰` | 만료 전 정상 토큰은 `valid` |
| 4 | `http://127.0.0.1:8000/token?sub=alice&role=user&seconds=-1` | 발급된 토큰을 `/check?token=토큰`으로 검사하면 `expired` |
| 5 | `http://127.0.0.1:8000/tamper?token=토큰&role=admin` | 응답의 `forged`를 `/check?token=위조토큰`으로 검사하면 `invalid` |

`{{token}}`과 `{{forged}}`는 Postman 변수를 설정했을 때 사용하는 표기입니다. 서버 실행 후 `http://127.0.0.1:8000/docs`에서도 API를 확인할 수 있습니다.

## 폴더 구조

```text
AIservice-fastapi_basic/
├── requirements.txt             # 공통 패키지
├── step_start/                 # 첫 FastAPI 앱과 HTML
├── step_routing/               # 라우팅 예제
├── step_pydantic/              # 요청 검증과 과제
├── step_user_mysql/            # 회원 관리, SQL, Postman, 수업 교안
├── product_v1/product_v1/      # 상품 재고 관리 학생용·강사용 자료
├── step_orm_basic/             # SQLAlchemy 단계별 실습
├── step_auth/                  # 인증·세션 실습과 테스트
└── step_thread/                # 쓰레드 학생용·강사용 자료
```

## 시작하기

1. 저장소를 내려받고 루트에서 가상환경과 공통 패키지를 준비합니다. 아래 명령은 Windows PowerShell 기준입니다.

   ```powershell
   git clone https://github.com/wjsworud1025/AIservice-fastapi_basic.git
   cd AIservice-fastapi_basic
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. 첫 예제를 실행합니다. 템플릿을 사용하는 예제는 해당 `main.py` 폴더에서 실행해야 합니다.

   ```powershell
   cd step_start
   uvicorn main:app --reload
   ```

3. 브라우저에서 `http://127.0.0.1:8000/`, `http://127.0.0.1:8000/about`, `http://127.0.0.1:8000/docs`를 확인하고 `Ctrl+C`로 서버를 종료합니다.

4. 다른 실습은 해당 폴더의 교안과 `requirements.txt`를 확인합니다. 인증 실습은 `step_auth/requirements.txt`의 추가 패키지가 필요하며, 각 단계 폴더에서 TODO를 작성한 후 `pytest -v`로 확인할 수 있습니다.

5. MySQL 실습은 MySQL 서버와 DB 생성 권한이 필요합니다. [`schema.sql`](step_user_mysql/sql/schema.sql) 또는 [`setup.sql`](step_orm_basic/sql/setup.sql)과 각 코드의 접속 설정을 자신의 환경에 맞게 확인하세요.

## 수업 자료

- [회원 관리 MySQL 수업 교안](step_user_mysql/회원관리_MySQL_수업교안.md): DB 준비, 회원 API와 화면, v1·v2 구조 및 테스트
- [상품 재고 관리 수업 가이드](product_v1/product_v1/재고관리_v1_수업가이드.md): 상품 과제와 기능별 진행 순서
- [인증과 세션 실습 가이드](step_auth/인증과세션_실습가이드.md): 인증 단계, 테스트 및 메모 API 과제
- [파이썬 쓰레드 수업 교안](step_thread/파이썬_쓰레드_수업교안.md): 동시성 예제, FastAPI 연결 및 주문 과제

이 저장소는 학습용입니다. 예제의 DB 접속 정보와 인증 키를 실제 서비스에 그대로 사용하지 마세요.

---

[← 3-1 TCP 소켓](https://github.com/wjsworud1025/network_programming) · [전체 학습 경로](https://github.com/wjsworud1025/wjsworud1025#학습-경로) · [다음 → 3-3 인증·저장을 갖춘 메모 앱](https://github.com/wjsworud1025/fastapi_memo)
