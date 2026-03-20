import socket
import threading

# Configurações de Rede (O "Endereço" do Socket)
HOST = '127.0.0.1'  # Localhost
PORT = 5000         # Porta de escuta

# Lista para gerenciar as conexões (Comunicação em Grupo)
clients = []

def broadcast(message, _client):
    """Envia a mensagem para todos os outros clientes conectados."""
    for client in clients:
        if client != _client:
            try:
                client.send(message)
            except:
                # Se falhar, removemos o cliente (Tolerância a Falhas)
                remove(client)

def handle_client(client):
    """Gerencia a thread individual de cada cliente."""
    while True:
        try:
            # Recebe dados do socket (Tamanho do buffer: 1024 bytes)
            message = client.recv(1024)
            if message:
                print(f"Mensagem recebida: {message.decode('utf-8')}")
                broadcast(message, client)
            else:
                remove(client)
                break
        except:
            continue

def remove(client):
    """Remove a conexão da lista se o cliente desconectar."""
    if client in clients:
        clients.remove(client)
        client.close()

def start_server():
    """Inicia o servidor e aceita novas conexões."""
    # AF_INET = IPv4 | SOCK_STREAM = TCP (Garante Integridade)
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[*] Servidor Online em {HOST}:{PORT}")

    while True:
        # O socket "aceita" a conexão (Modelo Cliente-Servidor)
        client, addr = server.accept()
        print(f"[*] Conexão estabelecida com {addr}")
        clients.append(client)

        # CRIA UMA THREAD para cada cliente (Escalabilidade/Paralelismo)
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

if __name__ == "__main__":
    start_server()