### pg-main 1개 pg-replica, pg-replica2 복제서버 2개 만들어서 실행하는 실습
>pg-main의 호스트 포트는 5431, pg-replica: 5433, pg-replica2: 5434

```bash
# 네트워크 생성
docker network create db-net

# Volume 3개 생성 (Main 1개, Replica 2개)
docker volume create pg-main-volume
docker volume create pg-replica-volume
docker volume create pg-replica2-volume

# pg-main db 컨테이너 생성
# replica 가 동작하기 위해선 외부 port를 변경해야한다
# wal_level=replica : log를 상세하게 쓰기
# -c max_wal_senders=10 : 복제 DB 를 최대 10개를 생성
# -c archive_mode=on : 로그가 유실되지 않도록 많이 쌓이면 압축해서 보관하도록 
docker run -d \
    -p 5431:5432 \
    -e POSTGRES_USER=scott \
    -e POSTGRES_PASSWORD=tiger \
    -e POSTGRES_DB=scott_db \
    -v pg-main-volume:/var/lib/postgresql/data \
    --network db-net \
    --name pg-main \
    postgres:15 \
    postgres -c wal_level=replica -c max_wal_senders=10 -c archive_mode=on

# 외부 접속 관련 설정 바꾸기
docker exec -i pg-main bash -c "echo 'host replication scott 0.0.0.0/0 md5' >> /var/lib/postgresql/data/pg_hba.conf"

# 위의 설정이 적용되는 데 약간 시간이 필요해..
sleep 10

# 바뀐 방화벽 설정 즉시 적용 (엔진 재시작 없이 설정만 리로드!)
docker exec -i pg-main psql -U scott -d scott_db -c "SELECT pg_reload_conf();"

# 복제한 replica db 가 사용할 데이터를 pg-main 으로부터 가져와서 임시 폴더에 저장

docker exec -i pg-main pg_basebackup -d "host=pg-main user=scott password=tiger" -D /tmp/replica_data -Fp -Xs -P -R

# 임시 폴더에 있는 내용을 host 의 ./replica_snapshot 폴더에 copy 한다
docker cp pg-main:/tmp/replica_data ./replica_snapshot

# replica db 가 사용할 볼륨에 미리 넣어둔다
sudo cp -r ./replica_snapshot/* /var/lib/docker/volumes/pg-replica-volume/_data/
sudo cp -r ./replica_snapshot/* /var/lib/docker/volumes/pg-replica2-volume/_data/


# replica db container 실행
docker run -d \
    -p 5433:5432 \
    -v pg-replica-volume:/var/lib/postgresql/data \
    --network db-net \
    --name pg-replica \
    postgres:15


docker run -d \
    -p 5434:5432 \
    -v pg-replica2-volume:/var/lib/postgresql/data \
    --network db-net \
    --name pg-replica2 \
    postgres:15

# 샘플 데이터 밀어넣기
docker exec -i pg-main psql -U scott -d scott_db <<-EOF
    CREATE TABLE member(num SERIAL PRIMARY KEY, name VARCHAR(20), addr TEXT);
    INSERT INTO member (name, addr) VALUES('kim', 'seoul');
    INSERT INTO member (name, addr) VALUES('lee', 'pusan');
EOF


# pg-replica 에 해당 데이터가 존재하는지 확인하기
docker exec -i pg-replica psql -U scott -d scott_db -c "SELECT * FROM member;"

docker exec -i pg-replica2 psql -U scott -d scott_db -c "SELECT * FROM member;"

# pg-main 에 row 하나 더 추가하고
docker exec -i pg-main psql -U scott -d scott_db -c "INSERT INTO member (name, addr) VALUES('park', 'incheon');"



# 다시 pg-replica 에서 select 해보기
docker exec -i pg-replica psql -U scott -d scott_db -c "SELECT * FROM member;"

docker exec -i pg-replica2 psql -U scott -d scott_db -c "SELECT * FROM member;"

# clear
docker container rm -f $(docker ps -aq)
docker network rm db-net
docker volume rm pg-main-volume pg-replica-volume pg-replica2-volume
rm -rf ./replica_snapshot
```