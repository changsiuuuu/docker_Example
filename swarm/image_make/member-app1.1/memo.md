
1. 이미지 내부를 열기 위해 임시 컨테이너 생성 (실행은 안 시킵니다)
docker create --name temp_container myoli999/member-app:1.1

# 2. 컨테이너 내부의 /src/main.py 파일을 현재 리눅스 경로(.)로 복사해오기
docker cp temp_container:/app/main.py ./main.py

# 3. 볼일 다 본 임시 껍데기 컨테이너 삭제
docker rm temp_container

```bash

#이미지를 빌드하고 docker hub 에 올리기 
docker build -t <도커허브아이디>/member-app:1.0 .
# push
docker push changsiuuuu

restful API
GET -> 컨텐츠를 가져오기 위한 목적
POST -> 컨텐츠를 전송하기 위한 목적
PATCH -> 컨텐츠를 일부 수정하기 위한 목적
PUT -> 컨텐츠를 전체 수정하기 위한 목적
DELETE -> 컨텐츠를 삭제하기 위한 목적

GET     /members    <- 회원 전체 목록 불러오기구나
GET     /members/1  <- 1번 회원 목록을 불러오겠구나
POST    /members    <- 회원 추가하겠구나
PATCH   /members/1  <- 1번회원 정보 일부를 수정하겠구나
PUT     /members/1  <- 1번회원 정보 전체를 수정하겠구나
DELETE  /members/1  <- 1번회원 정보를 삭제하겠구나