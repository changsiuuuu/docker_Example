# memo.md파일
## Dockerfile 을 이용해서 Image 생성
### container 실행 테스트

```bash
# Dockerfile을 현재경로에 만들어두고
# 이미지 만들기

docker build -t python-app2 .

# 컨테이너 실행
docker run -d -p 8001:8000 --name python-app2 python-app2:latest # 8001포트는 8000으로 app1이 돌아가고있어서

# 컨테이너의 자세한 정보 조회
docker inspect python-app2

# container 아이피 주소 확인 후 요청해보기
curl 172.17.0.3:8000

# 실행중 container 조회
docker container ls

# container 안으로 들어가보기
docker exec -it python-app2 /bin/bash

# 이제 컨테이너를 제거해보자

# 스탑하고 제거할수도있고 -f 로 제거할수도잇다
docker container stop python-app2

docker container rm python-app2

docker container rm -f python-app2

# 중지된것도 보는 ls
docker container ls -a
```