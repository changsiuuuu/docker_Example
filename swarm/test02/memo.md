
### cluster 환경에 배포할 이미지는 docker container 레지스트리 (docker hub)에 미리 등록이 되어있어야 한다.

```bash
# 클러스터에서 사용할 이미지를 빌드해서
docker build -t changsiuuuu/swarm-fastapi:1.0 .
# docker hub에 미리 올려놓기
docker push changsiuuuu/swarm-fastapi:1.0
```

### docker stack 실행하기
```bash
docker stack deploy -c <파일명> <stack명>
```