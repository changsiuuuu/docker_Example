### postgres main 과 replica 를 swarm 클러스터에 만들기

#### 1. nfs 서버에 공유 폴더를 생성한다.
```bash
# nfs 서버 안에서 실행
# ubuntu01 에 설정해뒀는데./make-nfs.sh postgres_replica
./make-nfs.sh postgres_main

```

#### 2. postgres DB 를 배포
```bash
# db-app 이라는 이름으로 docker-stack.yaml 배포하기
docker stack deploy -c docker-stack.yaml db-app

# 웹 브라우저에서
http://172.16.8.200:8080
http://172.16.8.200:8080/members

# post 방식으로 json 문자열 보내서 회원정보가 추가되는지 확인
curl -X POST http://172.16.8.200:8080/members \
     -H "Content-Type: application/json" \
     -d '{"name": "park", "addr": "jeju"}'

# 웹브라우저에서
http://172.16.8.200:8080/docs
# swagger 를 이요해서 api 테스트

# 거기 가서 try it out 하면 직접 실행해볼수있다..


```