### nfs 서버에 공유 폴더르 만들고 해당 폴더를 postgres 가 volume 으로 사용하도록 설정하기

```bash
# nfs 서버로 가서 아래를 실행해서 공유폴더 생성
./make-nfs.sh postgres_data
```

### 미리 nfs 에 폴더를 만들어두고 이렇게 설정해서 nfs volume 을 사용할 수 있다
```yaml
volumes:
  # volume에서 제공해주는 nfs 기능을 이용해서 nfs 연동된 volume 사용하기
  # 172.16.8.203 nfs 서버에 미리 폴더를 생성해둔다..
  postgres_data:
    driver: local
    driver_opts:
      type: nfs
      o: addr=172.16.8.203,rw,nfsvers=4
      device: ":/nfs/shared/postgres_data"
```

## 자주 사용하는 yaml 형식 문자열을 vs code 에 저장해놓고 편하게 불러다 쓰기
### snippet generator 접속
```yaml
${1:volume_name}:
  driver: local
  driver_opts:
    type: nfs
    o: addr=${2:172.16.8.203},rw,nfsvers=4
    device: ":/nfs/shared/${3:folder_name}"

# 이걸 계속 입력하기 귀찮다.. 

"nfs volume config": {
  "prefix": "nfs",
  "body": [
    "${1:volume_name}:",
    "  driver: local",
    "  driver_opts:",
    "    type: nfs",
    "    o: addr=${2:172.16.8.203},rw,nfsvers=4",
    "    device: \":/nfs/shared/${3:folder_name}\""
  ],
  "description": "nfs volume config"
}
이걸 프리퍼런스 -> 콘피규어 스니펫 -> yaml.json 에 붙여넣기
```