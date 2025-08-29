import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:5000"

def test_clientes():
    print("=== Testando CRUD de Clientes ===")
    
    # Criar cliente
    cliente_data = {
        "nome": "João Silva",
        "email": "joao@email.com",
        "cpf": "12345678901",
        "data_nascimento": "1990-05-15"
    }
    
    response = requests.post(f"{BASE_URL}/clientes", json=cliente_data)
    print(f"Criar cliente: {response.status_code} - {response.json()}")
    
    if response.status_code == 201:
        cliente_id = response.json()["id"]
        
        # Listar clientes
        response = requests.get(f"{BASE_URL}/clientes")
        print(f"Listar clientes: {response.status_code} - {len(response.json())} clientes")
        
        # Obter cliente específico
        response = requests.get(f"{BASE_URL}/clientes/{cliente_id}")
        print(f"Obter cliente: {response.status_code} - {response.json()}")
        
        # Atualizar cliente
        update_data = {"nome": "João Santos"}
        response = requests.put(f"{BASE_URL}/clientes/{cliente_id}", json=update_data)
        print(f"Atualizar cliente: {response.status_code} - {response.json()}")
        
        return cliente_id
    
    return None

def test_produtos():
    print("\n=== Testando CRUD de Produtos ===")
    
    # Criar produto
    produto_data = {
        "nome": "Notebook Dell",
        "preco": 2500.00,
        "descricao": "Notebook para trabalho",
        "categoria": "Eletrônicos"
    }
    
    response = requests.post(f"{BASE_URL}/produtos", json=produto_data)
    print(f"Criar produto: {response.status_code} - {response.json()}")
    
    if response.status_code == 201:
        produto_id = response.json()["id"]
        
        # Listar produtos
        response = requests.get(f"{BASE_URL}/produtos")
        print(f"Listar produtos: {response.status_code} - {len(response.json())} produtos")
        
        # Obter produto específico
        response = requests.get(f"{BASE_URL}/produtos/{produto_id}")
        print(f"Obter produto: {response.status_code} - {response.json()}")
        
        return produto_id
    
    return None

def test_vendas(cliente_id, produto_id):
    print("\n=== Testando CRUD de Vendas ===")
    
    if not cliente_id or not produto_id:
        print("Não é possível testar vendas sem cliente e produto")
        return
    
    # Criar venda
    venda_data = {
        "id_cliente": cliente_id,
        "id_produto": produto_id,
        "valor_total": 2500.00
    }
    
    response = requests.post(f"{BASE_URL}/vendas", json=venda_data)
    print(f"Criar venda: {response.status_code} - {response.json()}")
    
    # Listar vendas
    response = requests.get(f"{BASE_URL}/vendas")
    print(f"Listar vendas: {response.status_code} - {len(response.json())} vendas")

def test_dashboard():
    print("\n=== Testando Dashboard ===")
    
    # Consolidar dados
    response = requests.post(f"{BASE_URL}/dashboard/consolidar")
    print(f"Consolidar dados: {response.status_code} - {response.json()}")
    
    # Obter dashboard completo
    response = requests.get(f"{BASE_URL}/dashboard")
    print(f"Dashboard completo: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"  Total clientes: {data['total_clientes']}")
        print(f"  Total produtos: {data['total_produtos']}")
        print(f"  Total vendas: {data['vendas']['total']}")
        print(f"  Valor total: R$ {data['vendas']['valor_total']}")
        print(f"  Produto mais vendido: {data['produto_mais_vendido']['produto']}")

if __name__ == "__main__":
    try:
        print("Iniciando testes da API...")
        
        cliente_id = test_clientes()
        produto_id = test_produtos()
        test_vendas(cliente_id, produto_id)
        test_dashboard()
        
        print("\n✅ Testes concluídos!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar ao servidor. Certifique-se de que a aplicação está rodando.")
    except Exception as e:
        print(f"❌ Erro durante os testes: {e}")

