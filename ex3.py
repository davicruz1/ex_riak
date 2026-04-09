import requests
import json

BASE_URL = "http://localhost:8089"
BUCKET = "exemplos"

def gravar_json():
    key = "cliente_json"
    url = f"{BASE_URL}/buckets/{BUCKET}/keys/{key}"
    
    dados = {
        "id": 1,
        "nome": "Seu Zé",
        "cidade": "Indaiatuba"
    }
    
    resposta = requests.put(
        url,
        headers={"Content-Type": "application/json"},
        data=json.dumps(dados).encode("utf-8")
    )
    print(f"[JSON] Status gravação: {resposta.status_code}")

def gravar_texto():
    key = "mensagem_texto"
    url = f"{BASE_URL}/buckets/{BUCKET}/keys/{key}"
    
    conteudo = "Este é um texto simples gravado no Riak."
    
    resposta = requests.put(
        url,
        headers={"Content-Type": "text/plain"},
        data=conteudo.encode("utf-8")
    )
    print(f"[TEXTO] Status gravação: {resposta.status_code}")

def gravar_xml():
    key = "pedido_xml"
    url = f"{BASE_URL}/buckets/{BUCKET}/keys/{key}"
    
    conteudo = """<?xml version="1.0" encoding="utf-8"?>
    <pedido>
        <numero>1001</numero>
        <cliente>Cleber</cliente>
        <valor>159.90</valor>
    </pedido>"""
    
    resposta = requests.put(
        url,
        headers={"Content-Type": "application/xml"},
        data=conteudo.encode("utf-8")
    )
    print(f"[XML] Status gravação: {resposta.status_code}")

def listar_chaves_bucket():
    url = f"{BASE_URL}/buckets/{BUCKET}/keys?keys=true"
    resposta = requests.get(url)
    
    print(f"\n[LISTAR CHAVES] Status: {resposta.status_code}")
    
    if resposta.status_code == 200:
        dados = resposta.json()
        return dados.get("keys", [])
    
    print("Não foi possível listar as chaves.")
    return []

def consultar_registro(key):
    url = f"{BASE_URL}/buckets/{BUCKET}/keys/{key}"
    resposta = requests.get(url)
    
    print(f"\n[CONSULTA] Key: {key}")
    print(f"Status: {resposta.status_code}")
    
    if resposta.status_code != 200:
        print(f"Erro ao consultar: {resposta.text}")
        return

    content_type = resposta.headers.get("Content-Type", "desconhecido")
    print(f"Content-Type: {content_type}")

    if "application/json" in content_type:
        try:
            print("Conteúdo JSON:")
            print(json.dumps(resposta.json(), indent=4, ensure_ascii=False))
        except:
            print("Erro ao processar JSON.")
            print(resposta.text)
    else:
        print("Conteúdo:")
        print(resposta.text)

def main():
    print("Gravando registros no Riak...\n")
    gravar_json()
    gravar_texto()
    gravar_xml()
    
    print("\nConsultando todas as chaves do bucket...")
    chaves = listar_chaves_bucket()
    
    print("\nChaves encontradas:")
    for chave in chaves:
        print("-", chave)
        
    print("\nConsultando conteúdo de cada chave...")
    for chave in chaves:
        consultar_registro(chave)

if __name__ == "__main__":
    main()