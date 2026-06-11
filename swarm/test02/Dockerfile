# step02/Dockerfile

# Base 이미지
FROM python:3.11-slim

# Container에 앱이 복사되는 폴더 지정
WORKDIR /app

# 3. 종속성 파일 먼저 현재경로에 복사
COPY requirements.txt .

# 4. 패키지 설치
RUN pip install --no-cache-dir -r requirements.txt

# 5. 소스코드 복사
COPY src/ .

# 6. 8000포트를 사용한다고 명시
EXPOSE 8000

# 7. FastAPI 실행 (Uvicorn 사용)
# --host 0.0.0.0 은 컨테이너 외부 연결을 위해 필요
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]