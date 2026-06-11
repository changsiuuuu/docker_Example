### postgres db 컨테이너 만들기
```bash
# 컨테이너 실행시에 주입되는 환경변수를 -e 옵션으로 주입할수있다
# postgres:15 이미지를 만든사람이 설정한대로 환경변수를 주입해주면 동작한다
# 컨테이너 실행시에 정해진 환경 변수값이 존재한다면 그값에 따라서 동작한다
docker run -d \
    -p 5432:5432 \
    -e POSTGRES_USER=scott \
    -e POSTGRES_PASSWORD=tiger \
    -e POSTGRES_DB=scott_db \
    --name my-postgres \
    postgres:15

# 실행중인 container 에 =it 인터렉티브 하게 접속해서 bash 로 들어가기 
docker exec -it my-postgres /bin/bash

# container 안에서 설정된 환경변수 확인
echo $POSTGRES_USER
echo $POSTGRES_PASSWORD
echo $POSTGRES_DB

# DB 접속하기 컨테이너 내부에서 접속할땐 비밀번호를 물어보지않는다(이미 권한이있다고)
psql -U scott -d scott_db
# 접속해서 table 만들고 sample 데이터를 넣은다음 외부에서 (DBeaver) 접속테스트 완료
# DB 에서 빠져나온다음 exit해서 host로 나온다

# 컨테이너 정지
docker container stop my-postgres
# 컨테이너를 정지한다음 테스트하면 실패한다

# 다시 start
docker container start my-postgres
# 접속이 되고 데이터도 유지

# container 를 삭제후에 다시 런 해본다면
docker container rm -f my-postgres

docker run -d \
    -p 5432:5432 \
    -e POSTGRES_USER=scott \
    -e POSTGRES_PASSWORD=tiger \
    -e POSTGRES_DB=scott_db \
    --name my-postgres \
    postgres:15

# 테이블이 없다..
# 외부 볼륨의 필요성이 느껴진다
# 외부 volume 만들기
docker volume create pgdata
# 만들어진 volume 확인
docker volume ls

# 만들어진 volume 을 사용하는 container 를 다시 run 하기
docker run -d \
    -p 5432:5432 \
    -e POSTGRES_USER=scott \
    -e POSTGRES_PASSWORD=tiger \
    -e POSTGRES_DB=scott_db \
    -v pgdata:/var/lib/postgresql/data \
    --name my-postgres \
    postgres:15

# 볼륨을 사용하는 컨테이너에 -it 하게 접속 후 scott 계정으로 postgres db 에 들어간다음
# member 테이블을 만들고 sample 데이터를 인서트 한 뒤
# 컨테이너 빠져나와서 삭제 후 run
# 데이터가 유지되는지 확인하기

# db container 에 다른 container 가 접근해서 data를 insert, update, delete, select
# 할수있게 network 설정

# 컨테이너를 삭제하고 다시 run한다
docker container rm -f my-postgres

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

# 다른 컨테이너를 만들때
# docker run --network my-net --name web-service
# 이렇게 동일한 네트워크로 묶어주면
# 컨테이너가 서로 ip주소 대신에 container 의 이름으로 연결할 수  있다

# 실행된 container 의 자세한 정보는
docker container inspect my-postgres | grep IPAddress
# ip 주소가 my-net network 대역의 ip주소인것을 알 수 있다..

```