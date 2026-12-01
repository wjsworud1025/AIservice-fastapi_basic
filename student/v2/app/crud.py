def create_user(conn, name: str, phone: str, hashed_pw: str) -> int:
    # TODO 5-1: INSERT INTO user (name, phone, password) VALUES (%s, %s, %s)
    #   실행 후 cur.lastrowid(새 회원 id)를 저장 → commit → id 반환
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO user (name, phone, password) VALUES (%s, %s, %s)",
            (name, phone, hashed_pw)
        )
        new_id = cur.lastrowid
    conn.commit()
    return new_id


def get_users(conn) -> list:
    # TODO 5-2: SELECT id, name, phone, created_at FROM user ORDER BY id DESC
    #   cur.fetchall() 반환   (password 컬럼은 조회하지 않기!)
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, phone, created_at FROM user ORDER BY id DESC")
        return cur.fetchall()


def get_user(conn, user_id: int):
    # TODO 5-3: SELECT id, name, phone, created_at FROM user WHERE id = %s
    #   cur.fetchone() 반환   (없으면 None)
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, phone, created_at FROM user WHERE id = %s",(user_id))
        return cur.fetchone()


def get_password_hash(conn, user_id: int):
    # TODO 5-4: SELECT password FROM user WHERE id = %s
    #   row = cur.fetchone() → row가 있으면 row["password"], 없으면 None 반환
    with conn.cursor() as cur:
        cur.execute("SELECT password FROM user WHERE id = %s",(user_id,))
        row = cur.fetchone()
    return row["password"] if row else None


def update_password(conn, user_id: int, hashed_pw: str) -> None:
    # TODO 5-5: UPDATE user SET password = %s WHERE id = %s → commit
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE user SET password = %s WHERE id = %s",
            (hashed_pw, user_id),
        )
    conn.commit()


def delete_user(conn, user_id: int) -> None:
    # TODO 5-6: DELETE FROM user WHERE id = %s → commit
    with conn.cursor() as cur:
        cur.execute("DELETE FROM user WHERE id = %s",(user_id,))
    conn.commit()
