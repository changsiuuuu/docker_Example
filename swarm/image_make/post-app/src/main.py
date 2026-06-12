from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import os
from datetime import datetime

app = FastAPI(docs_url="/posts/docs", openapi_url="/posts/openapi.json")

# 환경변수 매핑 (프록시 쓰기: 5432, 읽기: 5433)
WRITABLE_URL = os.getenv("WRITABLE_URL", "postgresql://scott:tiger@localhost:5432/scott_db")
READONLY_URL = os.getenv("READONLY_URL", "postgresql://scott:tiger@localhost:5433/scott_db")

# POST, PUT 요청으로 들어올 JSON 데이터 규격 정의
class PostCreate(BaseModel):
    writer: str
    title: str

@app.get("/")
def read_root():
    return {"message": "hello, post-app!"}

# =====================================================================
# [READ] 전체 게시글 조회 (읽기 전용 DB)
# =====================================================================
@app.get("/posts")
def read_posts():
    conn = psycopg2.connect(READONLY_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    cursor.execute("SELECT * FROM posts ORDER BY num DESC;")
    rows = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return {"status": "success", "data": rows}

# =====================================================================
# [READ] 단일 게시글 조회 (읽기 전용 DB)
# =====================================================================
@app.get("/posts/{num}")
def read_post(num: int):
    conn = psycopg2.connect(READONLY_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    cursor.execute("SELECT * FROM posts WHERE num = %s;", (num,))
    row = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if not row:
        raise HTTPException(status_code=404, detail="해당 게시글을 찾을 수 없습니다.")
        
    return {"status": "success", "data": row}

# =====================================================================
# [CREATE] 게시글 등록 (쓰기 전용 DB)
# =====================================================================
@app.post("/posts")
def save_post(post: PostCreate):
    conn = psycopg2.connect(WRITABLE_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute(
            "INSERT INTO posts (writer, title) VALUES (%s, %s) RETURNING *;",
            (post.writer, post.title)
        )
        new_post = cursor.fetchone()
        conn.commit()
        
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()
        
    return {"status": "success", "data": new_post}

# =====================================================================
# [UPDATE] 게시글 수정 (쓰기 전용 DB)
# =====================================================================
@app.put("/posts/{num}")
def update_post(num: int, post: PostCreate):
    conn = psycopg2.connect(WRITABLE_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute(
            "UPDATE posts SET writer = %s, title = %s WHERE num = %s RETURNING *;",
            (post.writer, post.title, num)
        )
        updated_post = cursor.fetchone()
        
        if not updated_post:
            conn.rollback()
            raise HTTPException(status_code=404, detail="수정할 게시글을 찾을 수 없습니다.")
            
        conn.commit()
        
    except HTTPException:
        raise 
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()
        
    return {"status": "success", "data": updated_post}

# =====================================================================
# [DELETE] 게시글 삭제 (쓰기 전용 DB)
# =====================================================================
@app.delete("/posts/{num}")
def delete_post(num: int):
    conn = psycopg2.connect(WRITABLE_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute(
            "DELETE FROM posts WHERE num = %s RETURNING *;",
            (num,)
        )
        deleted_post = cursor.fetchone()
        
        if not deleted_post:
            conn.rollback()
            raise HTTPException(status_code=404, detail="삭제할 게시글을 찾을 수 없습니다.")
            
        conn.commit()
        
    except HTTPException:
        raise
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()
        
    return {"status": "success", "data": deleted_post}
