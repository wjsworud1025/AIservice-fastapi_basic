import bcrypt


def hash_password(plain: str) -> str:
    # TODO 3-1: 평문 → 해시 문자열
    #   bcrypt는 bytes를 다룹니다 → 문자열.encode("utf-8") 로 변환
    #   bcrypt.hashpw(비밀번호bytes, bcrypt.gensalt()) → 결과 bytes를 .decode("utf-8")
    return bcrypt.hashpw(plain.encode("utf-8"),bcrypt.gensalt()).decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    # TODO 3-2: 평문과 해시 비교
    #   bcrypt.checkpw(평문bytes, 해시bytes) → True / False
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))
