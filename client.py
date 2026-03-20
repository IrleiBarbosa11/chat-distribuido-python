import socket
import threading

# Configurações do Servidor
HOST = '127.0.0.1'
PORT = 5000

def receive_messages(client):
    """Thread dedicada apenas para RECEBER mensagens (Escalabilidade)."""
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            print(f"\n[Mensagem do Grupo]: {message}")
        except:
            print("[!] Conexão com o servidor perdida.")
            client.close()
            break

def send_messages(client):
    """Thread dedicada apenas para ENVIAR mensagens (Interatividade)."""
    while True:
        message = input("")
        if message.lower() == 'sair':
            client.close()
            break
        client.send(message.encode('utf-8'))

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
        print(f"[*] Conectado ao Servidor em {HOST}:{PORT}")
        print("[*] Digite sua mensagem ou 'sair' para encerrar.\n")

        # Iniciando as Threads de forma paralela
        receive_thread = threading.Thread(target=receive_messages, args=(client,))
        receive_thread.start()

        send_thread = threading.Thread(target=send_messages, args=(client,))
        send_thread.start()
    except Exception as e:
        print(f"[!] Erro ao conectar: {e}")

if __name__ == "__main__":
    start_client()