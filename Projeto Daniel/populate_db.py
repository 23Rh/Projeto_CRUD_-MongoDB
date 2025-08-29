import sys
import os
import requests
import json

# Adiciona o diretório raiz ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app
from app.models import db
from app.consolidacao import consolidar_dados

BASE_URL = "http://localhost:5000"

def popular_clientes():
    clientes = [
        {
            "nome": "Maria Santos",
            "email": "maria@email.com", 
            "cpf": "11122233344",
            "data_nascimento": "1985-03-20"
        },
        {
            "nome": "Pedro Oliveira",
            "email": "pedro@email.com",
            "cpf": "55566677788", 
            "data_nascimento": "1992-07-10"
        },
        {
            "nome": "Ana Costa",
            "email": "ana@email.com",
            "cpf": "99988877766",
            "data_nascimento": "1988-12-05"
        }
    ]
    
    for cliente in clientes:
        try:
            response = requests.post(f"{BASE_URL}/clientes", json=cliente)
            print(f"Cliente {cliente['nome']}: {response.status_code}")
        except:
            print(f"Erro ao criar cliente {cliente['nome']}")

def popular_produtos():
    produtos = [
        {
            "nome": "Mouse Gamer",
            "preco": 150.00,
            "descricao": "Mouse para jogos",
            "categoria": "Periféricos"
        },
        {
            "nome": "Teclado Mecânico", 
            "preco": 300.00,
            "descricao": "Teclado mecânico RGB",
            "categoria": "Periféricos"
        },
        {
            "nome": "Monitor 24\"",
            "preco": 800.00,
            "descricao": "Monitor Full HD",
            "categoria": "Monitores"
        },
        {
            "nome": "Smartphone",
            "preco": 1200.00,
            "descricao": "Smartphone Android",
            "categoria": "Celulares"
        }
    ]
    
    for produto in produtos:
        try:
            response = requests.post(f"{BASE_URL}/produtos", json=produto)
            print(f"Produto {produto['nome']}: {response.status_code}")
        except:
            print(f"Erro ao criar produto {produto['nome']}")

def popular_vendas():
    vendas = [
        {"id_cliente": 1, "id_produto": 1, "valor_total": 150.00},
        {"id_cliente": 1, "id_produto": 2, "valor_total": 300.00}, 
        {"id_cliente": 2, "id_produto": 1, "valor_total": 150.00},
        {"id_cliente": 2, "id_produto": 3, "valor_total": 800.00},
        {"id_cliente": 3, "id_produto": 4, "valor_total": 1200.00},
        {"id_cliente": 3, "id_produto": 1, "valor_total": 150.00}
    ]
    
    for venda in vendas:
        try:
            response = requests.post(f"{BASE_URL}/vendas", json=venda)
            print(f"Venda cliente {venda['id_cliente']} produto {venda['id_produto']}: {response.status_code}")
        except:
            print(f"Erro ao criar venda")

if __name__ == "__main__":
    print("Populando banco de dados com dados de exemplo...")
    
    try:
        popular_clientes()
        popular_produtos() 
        popular_vendas()
        
        # Consolidar dados
        response = requests.post(f"{BASE_URL}/dashboard/consolidar")
        print(f"Consolidação: {response.status_code}")
        
        print("✅ Banco populado com sucesso!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        print("Certifique-se de que o servidor está rodando em http://localhost:5000")

