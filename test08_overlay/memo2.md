## custom overlay network 만들어보기 10.10.10.0/24 대역

### bridge switch 도 추가하기 
```bash
# ns1 이라는 격리된 network namespace 만들기
sudo ip netns add ns1
# ns2 이라는 격리된 network namespace 만들기
sudo ip netns add ns2
# br0 이라는 가상의 스위치 생성
sudo ip link add name br0 type bridge
# br0 스위치 up 활성화
sudo ip link set br0 up

# 1번 랜선 세트
sudo ip link add veth1_a type veth peer name veth1_b

# veth1_a는 br0에 연결
sudo ip link set veth1_a master br0 # br0에 종속(master)이 되도록 하겠다.
# veth1_a 켜기
sudo ip link set veth1_a up
# veth1_b는 ns1에 연결
sudo ip link set veth1_b netns ns1

# 2번 랜선 세트
sudo ip link add veth2_a type veth peer name veth2_b

# veth2_a는 br0에 연결
sudo ip link set veth2_a master br0 # br0에 종속(master)이 되도록 하겠다.
# veth2_a 켜기
sudo ip link set veth2_a up
# veth2_b는 ns2에 연결
sudo ip link set veth2_b netns ns2

# ns1 에 들어가서 veth1_b 설정하기
sudo ip netns exec ns1 ip addr add 10.10.10.1/24 dev veth1_b # ip 대역과 주소 설정
sudo ip netns exec ns1 ip link set veth1_b up # 활성화

# ns2 에 들어가서 veth2_b 설정하기
sudo ip netns exec ns2 ip addr add 10.10.10.2/24 dev veth2_b # ip 대역과 주소 설정
sudo ip netns exec ns2 ip link set veth2_b up # 활성화

# ns1에 들어가서 ns2 로 ping 날려보기
sudo ip netns exec ns1 ping 10.10.10.2 -c 5
# ns2에 들어가서 ns1 로 ping 날려보기
sudo ip netns exec ns2 ping 10.10.10.1 -c 5

# ns1 내부 (격리된 network 환경으로 진입) 에서 명령어 날리기
sudo nsenter --net=/var/run/netns/ns1 bash
ping 10.10.10.2 -c 5
ip a # 격리환경인거 확인
exit # 탈출
```