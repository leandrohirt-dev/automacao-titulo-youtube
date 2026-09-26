# Automação de Título do YouTube 🚀

Bem-vindo ao repositório do projeto **Automação de Título do YouTube**! Este projeto foi criado especialmente para você que acompanha o canal e quer aprender como o Python pode integrar e interagir com as APIs na vida real.

A ideia aqui é criar um script que atualiza automaticamente o título de um vídeo no YouTube usando a quantidade de *views*, *likes* e *comentários* que ele tem no momento em tempo real (estilo Tom Scott). 

## 🛠️ O que esse código faz?
O script `atualizar_titulo.py`:
1. Autentica no seu canal usando a API do YouTube (OAuth 2.0).
2. Pega as estatísticas (views, likes, comentários) de um vídeo específico (através do seu ID).
3. Atualiza o título do vídeo de forma formatada.
4. Fica rodando em segundo plano e repete o processo a cada 10 minutos.

## 🗂️ Pré-requisitos
Antes de rodar, você precisará:
- Python 3.x instalado na sua máquina.
- As bibliotecas necessárias instaladas.
- Um arquivo `client_secret.json` baixado do [Google Cloud Console](https://console.cloud.google.com/) (com a API do **YouTube Data API v3** ativada e permissão de edição/gerenciamento de vídeos configurados).
- Configurar a variável `ID_VIDEO` no código fonte com o ID do seu vídeo do YouTube.

## 🚀 Como rodar o projeto

Siga o passo a passo abaixo para rodar o código na sua própria máquina:

**1. Clone este repositório** (ou baixe os arquivos):
```bash
git clone https://github.com/leandrohirt-dev/automacao-titulo-youtube.git
cd automacao-titulo-youtube
```

**2. Crie e ative um ambiente virtual** (recomendado):
```bash
# No Windows
python -m venv venv
venv\Scripts\activate

# No Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Instale as dependências**:
```bash
pip install -r requirements.txt
```

**4. Adicione suas credenciais**:
Coloque o arquivo `client_secret.json` na mesma pasta do script `atualizar_titulo.py`.

**5. Execute o Script**:
```bash
python atualizar_titulo.py
```
Na primeira execução, uma janela do seu navegador será aberta para você fazer login na sua conta do Google/YouTube e autorizar as permissões do script. Depois disso, um arquivo pequeno chamado `token.pickle` será criado para manter você logado para as próximas checagens!

---

### 🐍 Quer aprender Python de verdade e criar coisas ainda mais incríveis?
Se você curtiu esse projeto e quer dar o próximo passo na sua carreira aprendendo Python do zero ao avançado, passo a passo, criando projetos reais e muito mais... 

**[👉 Conheça o meu Curso Completo de Python!](https://academify.com.br/?ref=github)**

Lá eu te pego pela mão e te ensino tudo o que você precisa para se tornar um programador de verdade: do básico até APIs, automações, bancos de dados e desenvolvimento completo. Te vejo lá!
