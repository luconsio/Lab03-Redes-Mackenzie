import socket

# Configurações de Rede - Grupo 10
IP_SERVIDOR = '127.0.0.1' # IP do computador onde o jogo vai rodar
PORTA = 10410             # 5 primeiros dígitos do seu TIA: 10410094

# Criação do socket UDP (User Datagram Protocol)
# Usamos DGRAM porque é mais rápido para jogos
cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("=" * 40)
print("  CONTROLE REMOTO - GRUPO 10")
print(f"  Conectando na porta: {PORTA}")
print("=" * 40)

try:
    while True:
        # Captura o dado de entrada (Força do Arremesso)
        forca = input("Digite a força do arremesso (1-100) ou 'QUIT' para sair: ")

        if forca.upper() == 'QUIT':
            break

        # Transmissão dos dados via socket
        # O dado precisa ser codificado em bytes para o transporte
        cliente.sendto(forca.encode('UTF-8'), (IP_SERVIDOR, PORTA))
        print(f" Dado '{forca}' enviado com sucesso!")

except Exception as e:
    print(f"Erro na transmissão: {e}")

finally:
    cliente.close()
    print("Controle encerrado.")