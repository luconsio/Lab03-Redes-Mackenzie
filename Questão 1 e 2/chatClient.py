import socket

TCP_IP = '127.0.0.1'
TCP_PORTA = 10439
TAMANHO_BUFFER = 1024

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((TCP_IP, TCP_PORTA))

print("=" * 40)
print("  CLIENTE CHAT TCP - Porta 10439")
print("=" * 40)
print("Conectado ao servidor!")
print("Digite QUIT para encerrar o chat.")
print("-" * 40)

while True:
    # Cliente digita mensagem
    mensagem = input("Você: ")
    cliente.send(mensagem.encode('UTF-8'))

    # Verifica se o cliente enviou QUIT
    if mensagem.upper() == 'QUIT':
        print("Você encerrou o chat.")
        break

    # Recebe resposta do servidor
    data = cliente.recv(TAMANHO_BUFFER)
    if not data:
        print("Servidor desconectou.")
        break

    mensagem_servidor = data.decode('UTF-8')
    print(f"Servidor: {mensagem_servidor}")

    # Verifica se o servidor enviou QUIT
    if mensagem_servidor.upper() == 'QUIT':
        print("Servidor encerrou o chat.")
        break

cliente.close()
print("-" * 40)
print("Conexão encerrada.")