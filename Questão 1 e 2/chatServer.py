import socket

TCP_IP = '0.0.0.0'
TCP_PORTA = 10439
TAMANHO_BUFFER = 1024

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind((TCP_IP, TCP_PORTA))
servidor.listen(1)

print("=" * 40)
print("  SERVIDOR CHAT TCP - Porta 10439")
print("=" * 40)
print("Aguardando conexão do cliente...\n")

conn, addr = servidor.accept()
print(f"Cliente conectado: {addr}")
print("Digite QUIT para encerrar o chat.")
print("-" * 40)

while True:
    # Recebe mensagem do cliente
    data = conn.recv(TAMANHO_BUFFER)
    if not data:
        print("Cliente desconectou.")
        break

    mensagem_cliente = data.decode('UTF-8')
    print(f"Cliente: {mensagem_cliente}")

    # Verifica se o cliente enviou QUIT
    if mensagem_cliente.upper() == 'QUIT':
        print("Cliente encerrou o chat.")
        break

    # Servidor digita resposta
    resposta = input("Você: ")
    conn.send(resposta.encode('UTF-8'))

    # Verifica se o servidor enviou QUIT
    if resposta.upper() == 'QUIT':
        print("Você encerrou o chat.")
        break

conn.close()
servidor.close()
print("-" * 40)
print("Conexão encerrada.")