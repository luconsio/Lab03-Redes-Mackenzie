# 🏀 Laboratório 03: Aplicações com Sockets TCP e UDP
**Universidade Presbiteriana Mackenzie** **Disciplina:** Redes de Computadores  

### 👥 Grupo 10
* **Lucas Distretti Claudio** - TIA: 10410094
* **Bruno de Paula Souza** - TIA: 10439739

---

## 🎥 Demonstrações em Vídeo
> *Os vídeos abaixo contêm as explicações teóricas dos protocolos, análise de portas e a demonstração prática das aplicações em funcionamento, conforme exigido no roteiro.*

* **Vídeo 1 (Questões 1 e 2 - Análise e Chat TCP):** [https://www.youtube.com/watch?v=OpTEILYxee0]
* **Vídeo 2 (Questão 3 - Desafio de Arremesso UDP):** [https://www.youtube.com/watch?v=C3wruBbq0Hc]

---

## 💻 Atividade 2: Chat Bidirecional (TCP)
Implementação de um sistema de chat cliente-servidor utilizando o protocolo TCP, garantindo a entrega ordenada e confiável das mensagens.

* **Arquivos:** `Questão 1 e 2/chatServer.py` e `Questão 1 e 2/chatClient.py`
* **Porta de Comunicação:** `10410` (Baseada no TIA do aluno Lucas).
* **Encerramento:** A conexão é finalizada de forma segura (fechamento do socket) quando qualquer uma das partes digita o comando `QUIT`.

**Como testar:**
1. Abra um terminal e inicie o servidor: `python "Questão 1 e 2/chatServer.py"`
2. Abra um segundo terminal e conecte o cliente: `python "Questão 1 e 2/chatClient.py"`

---

## 🎮 Atividade 3: Jogo de Arremesso (Desafio UDP)
Uma aplicação interativa com interface gráfica (Pygame) controlada remotamente via Sockets UDP. O cliente age como um controle remoto, enviando datagramas com a força do arremesso para o servidor.

* **Arquivos:** `Questão 3/servidor_jogo.py` e `Questão 3/cliente_controle.py`
* **Destaques Técnicos:**
  * **Sockets Não-Bloqueantes:** O servidor UDP foi configurado como `setblocking(False)` para que o laço de repetição do jogo (renderização gráfica) não congele enquanto aguarda novos pacotes de rede.
  * **Baixa Latência:** O protocolo UDP foi escolhido por ser ideal para aplicações de tempo real.
  * **Sistema de Colisão e Física:** O servidor calcula a parábola (velocidade e gravidade) baseada no pacote recebido. Se o acerto for detectado, o sistema exibe a mensagem "KOBE! +3" e reposiciona a cesta aleatoriamente.

**Pré-requisitos:**
* Interpretador Python instalado.
* Biblioteca Pygame instalada (`pip install pygame`).

**Como testar:**
1. Abra um terminal e inicie a interface do jogo: `python "Questão 3/servidor_jogo.py"`
2. Abra um segundo terminal e inicie o controle: `python "Questão 3/cliente_controle.py"`
3. No terminal do controle, digite um valor numérico de força (ex: 80) e observe a renderização em tempo real no servidor.