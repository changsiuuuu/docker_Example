### FastAPI container 와 postgres container 를 동시에 만들어서 동일한 network 에서 동작하게 하기

```bash

# 외부 볼륨의 필요성이 느껴진다
# 외부 volume 만들기
docker volume create pgdata
# 만들어진 volume 확인
docker volume ls

# network를 추가로 구성하기
docker network create my-net
# network 목록 검색하기 
docker network ls

docker run -d \
    -p 5432:5432 \
    -e POSTGRES_USER=scott \
    -e POSTGRES_PASSWORD=tiger \
    -e POSTGRES_DB=scott_db \
    -v pgdata:/var/lib/postgresql/data \
    --network my-net \
    --name my-postgres \
    postgres:15

# 생성된 컨테이너를 접속해서 table 생성 및 sample 데이터 넣기
# docker exec -i my-postgres psql -U scott -d scott_db -c "실행할 sql 문" 따옴표 불편..
docker exec -i my-postgres psql -U scott -d scott_db <<-EOF
    CREATE TABLE member(num SERIAL PRIMARY KEY, name VARCHAR(20), addr TEXT);
    INSERT INTO member (name,addr) VALUES('kim', 'seoul');
    INSERT INTO member (name,addr) VALUES('lee', 'busan');
EOF
# 다른 컨테이너를 만들때
# docker run --network my-net --name web-service
# 이렇게 동일한 네트워크로 묶어주면
# 컨테이너가 서로 ip주소 대신에 container 의 이름으로 연결할 수  있다

# 실행된 container 의 자세한 정보는
docker container inspect my-postgres | grep IPAddress
# ip 주소가 my-net network 대역의 ip주소인것을 알 수 있다..

# Dockerfile 을 이용해서 my-fastapi:1.0 이미지 만들기
docker build -t my-fastapi:1.0 .

# 빌드된 이미지 확인 
docker images

docker run -d \
    -p 8000:8000 \
    -e DB_URL=postgresql://scott:tiger@my-postgres:5432/scott_db \
    --network my-net \
    --name my-fastapi \
    my-fastapi:1.0

# 현재 실행중이거나 정지중인 모든 container 삭제
docker container rm -f $(docker ps -aq)
```