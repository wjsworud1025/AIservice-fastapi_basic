# FastAPI + MySQL 회원 관리 실습

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8-4479A1?logo=mysql&logoColor=white)
![PyMySQL](https://img.shields.io/badge/DB-PyMySQL-blue)

FastAPI와 MySQL을 연결해 **회원가입 → 목록·상세 조회 → 비밀번호 변경 → 회원 탈퇴**를 구현하는 실습입니다. SQLAlchemy 대신 PyMySQL로 SQL을 직접 작성하고, 같은 기능을 JSON API와 HTML 화면에서 사용합니다.

📘 [수업 교안](회원관리_MySQL_수업교안.md) · 🧪 [회원 관리 v1](student/v1) · 📂 [회원 관리 v2](student/v2) · 📦 [상품 재고 관리 과제](student/pr)

---

## 무엇을 배우나요?

| 주제 | 학습 내용 | 확인 방법 |
| --- | --- | --- |
| MySQL 연결 | PyMySQL 연결, `DictCursor`, SQL 실행과 `commit()` | Workbench에서 테이블과 데이터 조회 |
| 안전한 입력 | Pydantic 검증, 휴대폰 정규표현식, SQL `%s` 바인딩 | 잘못된 입력과 중복 가입 요청 |
| 비밀번호 처리 | bcrypt 해시 저장과 본인 확인 | DB에서 해시 확인, 비밀번호 변경·탈퇴 요청 |
| API와 화면 | JSON API, Jinja2 템플릿, 폼과 리다이렉트 | Postman과 브라우저에서 같은 기능 사용 |
| 구조 분리 | DB 연결, CRUD, 업무 로직, 라우터의 역할 분리 | v1 단일 파일과 v2 폴더 구조 비교 |

---

## 실습 순서

| 단계 | 할 일 | 핵심 개념 |
| :---: | --- | --- |
| 1 | MySQL과 `user` 테이블 준비 | `UNIQUE`, `utf8mb4`, 생성·수정 시각 |
| 2 | v1에서 회원 관리 기능 작성 | 연결·SQL·검증·bcrypt·API·HTML |
| 3 | Postman과 브라우저로 요청하고 DB 확인 | 상태 코드와 데이터 변화 |
| 4 | v1 코드를 v2 폴더 구조로 분리 | `Depends`, 라우터, 책임 분리 |
| 5 | 상품 재고 관리 과제에 배운 내용 적용 | 상품 등록·조회·가격·재고 관리 |

`student/v1`에는 작성된 회원 관리 코드가 있으며, 주석의 STEP과 교안을 따라 각 부분을 비교할 수 있습니다. `student/v2`와 `student/pr`에는 아직 채워야 할 TODO가 있습니다. TODO 주석이 남아 있다는 것만으로 해당 부분이 미완성이라는 뜻은 아니므로 실제 코드를 함께 확인하세요.

## 저장소 구조

```text
step_user_mysql/
├─ README.md
├─ 회원관리_MySQL_수업교안.md          # 개념, 단계별 코드, 테스트와 과제
├─ sql/schema.sql                      # DB·회원 테이블 생성 및 확인 SQL
├─ postman/                            # 회원 관리 API 컬렉션
└─ student/
   ├─ v1/                              # 단일 파일 회원 관리 + HTML 템플릿
   ├─ v2/                              # app/과 라우터로 분리하는 회원 관리 실습
   └─ pr/                              # 상품 재고 관리 응용 과제
```

---

## 빠른 시작

1. **MySQL을 준비합니다.** MySQL 서버를 실행하고 Workbench에서 접속을 확인한 뒤 [`sql/schema.sql`](sql/schema.sql)을 실행합니다. DB와 테이블 생성에 필요한 권한이 있어야 합니다.

2. **v1 폴더에서 패키지를 설치합니다.** 아래 명령은 Windows PowerShell 기준입니다.

   ```powershell
   cd student/v1
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. **DB 접속 정보를 확인합니다.** [`student/v1/main.py`](student/v1/main.py)의 `DB_CONFIG`를 자신의 MySQL 환경에 맞게 설정합니다. 코드에 작성된 비밀번호를 다른 사람과 공유하지 않도록 주의하세요.

4. **서버를 실행합니다.** `student/v1` 폴더에서 실행해야 템플릿 경로가 맞습니다.

   ```powershell
   uvicorn main:app --reload
   ```

5. **결과를 확인합니다.** 브라우저에서 `http://127.0.0.1:8000/`을 열고, API 문서는 `http://127.0.0.1:8000/docs`에서 확인합니다. Postman에서는 [`회원관리_API.postman_collection.json`](postman/회원관리_API.postman_collection.json)을 가져올 수 있습니다.

v2와 상품 과제도 각 폴더의 `requirements.txt`를 사용하며, 필요한 TODO를 완성한 뒤 해당 폴더에서 서버를 실행합니다. 단계별 코드와 오류 해결은 [수업 교안](회원관리_MySQL_수업교안.md)을 참고하세요.

---

## 회원 관리 API

| 기능 | JSON API | HTML 화면 |
| --- | --- | --- |
| 회원가입 | `POST /api/users` | `GET /signup` → `POST /signup` |
| 목록 조회 | `GET /api/users` | `GET /` |
| 상세 조회 | `GET /api/users/{user_id}` | `GET /users/{user_id}` |
| 비밀번호 변경 | `PUT /api/users/{user_id}/password` | `POST /users/{user_id}/password` |
| 회원 탈퇴 | `DELETE /api/users/{user_id}` | `POST /users/{user_id}/delete` |

HTML 폼은 GET과 POST를 사용하므로 화면의 변경·삭제 요청은 별도의 POST 주소로 처리합니다. 휴대폰 번호는 `010-1234-5678` 형식이며, 비밀번호는 8~20자로 입력합니다. 중복 번호, 잘못된 입력, 본인 확인 실패도 함께 테스트해 보세요.

## MySQL에서 확인하기

```sql
USE fastapi_db;
DESC user;
SELECT id, name, phone, created_at, updated_at FROM user;
SELECT id, password, updated_at FROM user WHERE id = 1;
```

가입 후에는 새 행과 비밀번호 해시를, 변경 후에는 해시와 `updated_at`의 변화를 확인합니다. 탈퇴 후에는 해당 행이 삭제되었는지 조회합니다.
