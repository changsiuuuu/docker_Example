## custom overlay network 만들어보기 10.10.10.0/24 대역

### bridge switch 도 추가하기 , host를 통해서 internet 으로 나갈 수 있도록 설정 추가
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

# br0 스위치 본체에 gateway ip 부여하기
sudo ip addr add 10.10.10.254/24 dev br0
# ns1, ns2 방에서 밖으로 나갈때는 br0라는 gateway로 나가라는 이정표 세우기
sudo ip netns exec ns1 ip route add default via 10.10.10.254
sudo ip netns exec ns2 ip route add default via 10.10.10.254

# host os 커널에게 가상 패킷 (ip forward) 허용하도록 설정 (docker 를 설치하면서 이미 되어있음)
# sudo sysctl -w net.ipv4.ip_forward=1
# 외부로 나갈때 host의 공인 ip(172.16.8.200) 으로 나가도록 설정(NAT)
sudo iptables -t nat -A POSTROUTING -s 10.10.10.0/24 -o ens160 -j MASQUERADE

# ns1에 들어가서 ns2 로 ping 날려보기
sudo ip netns exec ns1 ping 10.10.10.2 -c 5
# ns2에 들어가서 ns1 로 ping 날려보기
sudo ip netns exec ns2 ping 10.10.10.1 -c 5

# ns1 내부 (격리된 network 환경으로 진입) 에서 명령어 날리기
sudo nsenter --net=/var/run/netns/ns1 bash
ping 10.10.10.2 -c 5
ip a # 격리환경인거 확인
exit # 탈출

# clear
sudo ip netns del ns1
sudo ip netns del ns2
sudo ip link del br0
# iptables 설정도 되돌리기
sudo iptables -t nat -D POSTROUTING -s 10.10.10.0/24 -o ens160 -j MASQUERADE
```