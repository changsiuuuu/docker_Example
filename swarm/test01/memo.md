### swarm/test01 swarm cluster 구성

```bash
# master node 에서 실행
docker swarm init --advertise-addr 172.16.8.200

#이걸 실행하면
#[user1@mgmt compose08]$ docker swarm init --advertise-addr 172.16.8.200
#Swarm initialized: current node (woxa4nwhfvsg56j3w8pmpsh3n) is now a manager.

#To add a worker to this swarm, run the following command:

#    docker swarm join --token SWMTKN-1-389pa0t4e5nfsk3f2iz0g1i@@@@@@@dfrywqoi9a@@@@@@@3v5-89nhyfqa3nrii@@@@@@@h2k71 172.16.8.200:2377

#To add a manager to this swarm, run 'docker swarm join-token manager' and follow the instructions.

#라고 뜬다..

docker swarm join --token SWMTKN-1-389pa0t4e5nfsk3f2iz0g1i@@@@@@@dfrywqoi9a@@@@@@@3v5-89nhyfqa3nrii@@@@@@@h2k71 172.16.8.200:2377

#이걸 worker node ( rocky01 ) 에서 실행 한다..

# cluster 의 상태 조회
docker node ls

# 클러스터에 테스트로 nginx 컨테이너 3개를 두개의 node 에 분산해서 배치하기
docker service create --name my-web --replicas 3 -p 8080:80 nginx

# 서비스 확인
docker service ls

# 서비스에서 돌아가는 컨테이너의 갯수를 동적으로 늘리거나 줄이기
docker service scale my-web=3

# 어디에 떠잇는지 확인
docker service ps my-web

# 서비스 제거 
docker service rm my-web
```
