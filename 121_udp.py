# basic lan 121 udp messaging
import socket as sk
from threading import Thread

ip = "0.0.0.0" # listening ip for listening on all interfaces, change if necessary
port = 4444 # listening port, change if necessary

target = "192.168.1.10" # target ip, change
target_port = 4444 # target port, change if necessary

peer = sk.socket(sk.AF_INET, sk.SOCK_DGRAM)

def recv():
    peer.bind((ip, port))

    while True:
        data, addr = peer.recvfrom(1024)
        print(f"[+] received: {data.decode()}")

def send():
    while True:
        data = input()
        peer.sendto(data.encode(), (target, target_port))
        print(f"[*]     sent: {data}")

r = Thread(target=recv, daemon=True)
s = Thread(target=send, daemon=True)

r.start()
s.start()
r.join()
s.join()

peer.close()
