### docker volume 을 미리 만들어두고 사용하기

```bash
# docker 가 관리하는 독립형 볼륨을 미리 만든다
docker volume create nginx-vol

# 만들어진 볼륨 확인
docker volume ls

# 미리 만든 볼륨을 사용하도록 container 실행하기
# -v <volume 이름>:<container 경로>

# case1 -> nginx-vol 폴더가 비어있고 : /usr/share/nginx/html 폴더에 파일이 있다면
# /usr/share/nginx/html 폴더에 있는 모든 파일이 nginx-vol 폴더로 복사가 된다

# case2 -> nginx-vol 에 파일이 있으면 nginx-vol 의 모든 파일이 /usr/share/nginx/html 폴더로 덮어쓰기가된다
docker run -d -p 80:80 -v nginx-vol:/usr/share/nginx/html --name my-nginx nginx:latest

# 만들어진 volume ( 관리형 volume ) 의 위치
# /var/lib/docker/volumes/<볼륨의이름>/_data

sudo ls /var/lib/docker/volumes/nginx-bol/_data

# 만든볼륨은 컨테이너 삭제되도 유지가 된다
# docker volume rm <volume 이름> 하면 삭제됨
```