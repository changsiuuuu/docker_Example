### container 안에 있는 특정 파일을 bind mount 한곳에 copy해서 사용할때도 있다.

```bash
# 임시 컨테이너를 실행
docker run -d --name tmp-nginx nginx:latest

# 내용 복사
docker cp tmp-nginx:/usr/share/nginx/html ./nginx-html

# 임시 컨테이너 삭제
docker container rm -f tmp-nginx

# 복사해온 파일을 사용하는 container 실행
docker run -d -p 80:80 -v ./nginx-html/html:/usr/share/nginx/html --name my-nginx nginx:latest

# ./nginx-html 내용 확인 후

# index.html 수정하면서 container 동작 확인하기
```