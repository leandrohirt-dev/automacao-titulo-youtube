import os
import sys
import time
import pickle
import schedule
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors
from google.auth.transport.requests import Request

ID_VIDEO = "COLOQUE_O_ID_DO_SEU_VIDEO"
ARQUIVO_SECRETO_CLIENTE = "client_secret.json"
ESCOPOS = ["https://www.googleapis.com/auth/youtube.force-ssl"]

def obter_servico_autenticado():
    credenciais = None
    
    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            credenciais = pickle.load(token)
            
    if not credenciais or not credenciais.valid:
        if credenciais and credenciais.expired and credenciais.refresh_token:
            credenciais.refresh(Request())
        else:
            fluxo = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
                ARQUIVO_SECRETO_CLIENTE, ESCOPOS
            )
            try:
                credenciais = fluxo.run_local_server(port=0)
            except Exception as erro:
                print(erro)
                return
            
        with open("token.pickle", "wb") as token:
            pickle.dump(credenciais, token)
            
    return googleapiclient.discovery.build("youtube", "v3", credentials=credenciais)

def atualizar_titulo_video(youtube):
    try:
        requisicao = youtube.videos().list(
            part="snippet,statistics",
            id=ID_VIDEO
        )
        resposta = requisicao.execute()
        
        if not resposta.get("items"):
            return

        info_video = resposta["items"][0]
        dados_snippet = info_video["snippet"]
        estatisticas = info_video["statistics"]
        
        contagem_views = estatisticas.get("viewCount", "0")
        contagem_likes = estatisticas.get("likeCount", "0")
        contagem_comentarios = estatisticas.get("commentCount", "0")
        
        views_formatado = f"{int(contagem_views):,}".replace(",", ".")
        likes_formatado = f"{int(contagem_likes):,}".replace(",", ".")
        comentarios_formatado = f"{int(contagem_comentarios):,}".replace(",", ".")
        
        novo_titulo = f"Este vídeo tem {views_formatado} views, {likes_formatado} likes e {comentarios_formatado} comentários!"
        
        if len(novo_titulo) > 100:
            novo_titulo = novo_titulo[:97] + "..."
            
        if dados_snippet["title"] == novo_titulo:
            return
            
        print(f"Atualizando de: '{dados_snippet['title']}' para: '{novo_titulo}'", flush=True)
        dados_snippet["title"] = novo_titulo
        
        requisicao_atualizacao = youtube.videos().update(
            part="snippet",
            body={
                "id": ID_VIDEO,
                "snippet": dados_snippet
            }
        )
        requisicao_atualizacao.execute()
        print("Título atualizado com sucesso no YouTube!", flush=True)
        
    except Exception as erro:
        print(f"Erro inesperado: {erro}", flush=True)

def tarefa_atualizar():
    print(f"[{time.strftime('%H:%M:%S')}] Iniciando verificação...", flush=True)
    try:
        servico_youtube = obter_servico_autenticado()
        atualizar_titulo_video(servico_youtube)
    except Exception as erro:
        print(f"Erro na execução do job: {erro}", flush=True)

if __name__ == "__main__":
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"
    
    print("Bot YouTube Ativo - Checagem a cada 10m")
    
    tarefa_atualizar()
    schedule.every(10).minutes.do(tarefa_atualizar)
    
    while True:
        schedule.run_pending()
        time.sleep(1)