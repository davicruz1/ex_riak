import requests
import json

class RiakClient:
    def __init__(self, base_url="http://localhost:8089"):
        self.base_url = base_url

    def criar_ou_atualizar(self, bucket, key, dados):
        url = f"{self.base_url}/buckets/{bucket}/keys/{key}"
        resposta = requests.put(
            url,
            headers={"Content-Type": "application/json"},
            data=json.dumps(dados)
        )
        return resposta.status_code

    def consultar(self, bucket, key):
        url = f"{self.base_url}/buckets/{bucket}/keys/{key}"
        resposta = requests.get(url)
        
        if resposta.status_code == 200:
            return resposta.json()
        return None

    def excluir(self, bucket, key):
        url = f"{self.base_url}/buckets/{bucket}/keys/{key}"
        resposta = requests.delete(url)
        return resposta.status_code

if __name__ == "__main__":
    cliente = RiakClient()

    bucket = "produtos"
    key = "100"

    produto = {
        "nome": "Notebook",
        "preco": 3500,
        "estoque": 10
    }

    # Criar/Atualizar
    status = cliente.criar_ou_atualizar(bucket, key, produto)
    print(f"Criação, status: {status}")

    # Consulta 1
    dado = cliente.consultar(bucket, key)
    print("Consulta 1:", dado)

    # Alteração
    produto_atualizado = {
        "nome": "Notebook",
        "preco": 3200,
        "estoque": 8
    }
    status = cliente.criar_ou_atualizar(bucket, key, produto_atualizado)
    print(f"Alteração, status: {status}")

    # Consulta 2
    dado = cliente.consultar(bucket, key)
    print("Consulta 2:", dado)