import requests
import json

BASE_URL = "http://localhost:8089" 
BUCKET = "clientes"
KEY = "1"

def criar_dado():
    url = f"{BASE_URL}/buckets/{BUCKET}/keys/{KEY}"
    
    dados = {
        "nome": "Maria Bethania",
        "cidade": "Indaiatuba",
        "idade": 40
    }
    
    try:
        resposta = requests.put(url, json=dados)
        
        print("CRIAR DADO")
        print(f"Status: {resposta.status_code}")
        
        if resposta.status_code in [200, 204]:
            print("Sucesso: Dado inserido com êxito!")
        else:
            print(f"Erro: {resposta.text}")
            
    except requests.exceptions.ConnectionError:
        print("Erro de conexão: Verifique se o Docker está rodando e se a porta 8089 está correta.")

    print("-" * 50)

if __name__ == "__main__":
    criar_dado()

def consultar_dado():
    url = f"{BASE_URL}/buckets/{BUCKET}/keys/{KEY}"
    resposta = requests.get(url)
    
    print("CONSULTAR DADO")
    print("Status:", resposta.status_code)
    
    if resposta.status_code == 200:
        print("Conteúdo:", resposta.json())
    else:
        print("Erro ao consultar:", resposta.text)
        
    print("-" * 50)

def alterar_dado():
    url = f"{BASE_URL}/buckets/{BUCKET}/keys/{KEY}"
    novos_dados = {
        "nome": "Milton Nascimento",
        "cidade": "Indaiatuba",
        "idade": 81,
        "profissao": "Cantor e Compositor"
    }
    
    resposta = requests.put(
        url,
        headers={"Content-Type": "application/json"},
        data=json.dumps(novos_dados)
    )
    
    print("ALTERAR DADO")
    print("Status:", resposta.status_code)
    print("-" * 50)

def main():
    criar_dado()
    consultar_dado()
    alterar_dado()
    consultar_dado()

if __name__ == "__main__":
    main()