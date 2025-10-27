import socket 
import threading
import sys

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 890))
client.send(b"Conexao aberta, pode enviar dados.")

def recebe_mensagens():
    while True:
        data = client.recv(1024)
        message = data.decode()
        print(f"\n[RECEBIDO] {message}")
        sys.stdout.write("Você: ")
        sys.stdout.flush()

receive_thread = threading.Thread(target=recebe_mensagens, daemon=True)
receive_thread.start()

while True:
    message_to_send = sys.stdin.readline().strip()
    if message_to_send.lower() == 'sair':
            client.send("Cliente desconectado.".encode())
            client.close()
            print("[VOCÊ] Desconectado.")
            break

    if message_to_send:
        client.send(message_to_send.encode())
    
    sys.stdout.write("Você: ")
    sys.stdout.flush()