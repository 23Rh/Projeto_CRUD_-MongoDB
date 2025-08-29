from app.models import Cliente, Produto, Venda, db
from app.nosql_service import (
    registrar_dashboard_total, 
    registrar_dashboard_produtos, 
    registrar_dashboard_vendas,
    registrar_produto_mais_vendido
)
from sqlalchemy import func

def consolidar_dados():
    """Consolida dados do SQL para o MongoDB"""
    
    # Total de clientes
    total_clientes = Cliente.query.count()
    registrar_dashboard_total(total_clientes)
    
    # Total de produtos
    total_produtos = Produto.query.count()
    registrar_dashboard_produtos(total_produtos)
    
    # Total de vendas e valor total
    vendas_stats = db.session.query(
        func.count(Venda.id_pedido),
        func.sum(Venda.valor_total)
    ).first()
    
    total_vendas = vendas_stats[0] or 0
    valor_total_vendas = float(vendas_stats[1] or 0)
    registrar_dashboard_vendas(total_vendas, valor_total_vendas)
    
    # Produto mais vendido
    produto_mais_vendido = db.session.query(
        Produto.nome,
        func.count(Venda.id_produto).label('quantidade')
    ).join(Venda).group_by(Produto.id_produto).order_by(
        func.count(Venda.id_produto).desc()
    ).first()
    
    if produto_mais_vendido:
        registrar_produto_mais_vendido(produto_mais_vendido[0], produto_mais_vendido[1])
    else:
        registrar_produto_mais_vendido("Nenhum", 0)
    
    print("Dados consolidados com sucesso!")

