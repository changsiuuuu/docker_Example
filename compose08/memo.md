# compose08/memo.md
```bash
# service 를 먼저 띄운다
docker compose up -d 

# pg-main 에 데이터 넣기
docker compose exec -T pg-main psql -U scott -d scott_db <<-EOF
    CREATE TABLE member(num SERIAL PRIMARY KEY, name VARCHAR(20), addr TEXT);
    INSERT INTO member (name,addr) VALUES('kim', 'seoul');
    INSERT INTO member (name,addr) VALUES('lee', 'busan');
EOF

# pg-replica에서 셀렉트
docker compose exec -T pg-replica psql -U scott -d scott_db <<-EOF
    SELECT * FROM member;
EOF

# main 에 또 추가
docker compose exec -T pg-main psql -U scott -d scott_db <<-EOF
    INSERT INTO member (name,addr) VALUES('Oh', 'kangnam');
EOF

# 또 SELECT
docker compose exec -T pg-replica psql -U scott -d scott_db <<-EOF
    SELECT * FROM member;
EOF

```