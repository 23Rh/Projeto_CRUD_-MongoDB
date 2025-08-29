from datetime import datetime
from app.models import Cliente, db, Produto, Venda


def criar_cliente(nome, email, cpf, data_nascimento):
    cliente = Cliente(
        nome=nome,
        email=email,
        cpf=cpf,
        data_nascimento=datetime.strptime(data_nascimento, "%Y-%m-%d").date()
    )
    db.session.add(cliente)
    db.session.commit()
    return cliente

def listar_clientes():
    return Cliente.query.all()

def obter_cliente(cliente_id):
    return Cliente.query.get(cliente_id)

def deletar_cliente(cliente_id):
    cliente = Cliente.query.get(cliente_id)
    if not cliente:
        return None
    db.session.delete(cliente)
    db.session.commit()
    return cliente

def atualizar_cliente(cliente_id, nome=None, email=None,
                      cpf=None, data_nascimento=None):
    cliente = Cliente.query.get(cliente_id)
    if not cliente:
        return None
    if nome:
        cliente.nome = nome
    if email:
        cliente.email = email
    if cpf:
        cliente.cpf = cpf
    if data_nascimento:
        cliente.data_nascimento = datetime.strptime(
            data_nascimento, "%Y-%m-%d").date()
    db.session.commit()
    return cliente

# ----------------- PRODUTOS -----------------
def criar_produto(nome, preco, descricao, categoria):
    produto = Produto(nome=nome, preco=preco, descricao=descricao, categoria=categoria)
    db.session.add(produto)
    db.session.commit()
    return produto

def listar_produtos():
    return Produto.query.all()

def obter_produto(produto_id):
    return Produto.query.get(produto_id)

def atualizar_produto(produto_id, nome=None, preco=None, descricao=None, categoria=None):
    produto = Produto.query.get(produto_id)
    if produto:
        if nome:
            produto.nome = nome
        if preco:
            produto.preco = preco
        if descricao:
            produto.descricao = descricao
        if categoria:
            produto.categoria = categoria
        db.session.commit()
    return produto

def deletar_produto(produto_id):
    produto = Produto.query.get(produto_id)
    if produto:
        db.session.delete(produto)
        db.session.commit()
    return produto

# ----------------- VENDAS -----------------
def criar_venda(id_cliente, id_produto, valor_total):

    venda = Venda(id_cliente=id_cliente, id_produto=id_produto, valor_total=valor_total)
    #produto.estoque -= quantidade  # baixa no estoque
    db.session.add(venda)
    db.session.commit()
    return venda

def listar_vendas():
    return Venda.query.all()

def obter_venda(venda_id):
    return Venda.query.get(venda_id)

def atualizar_venda(id_pedido, id_cliente=None, id_produto=None, valor_total=None):
    venda = Venda.query.get(id_pedido)
    if not venda:
        return None
    if id_cliente:
        venda.id_cliente = id_cliente
    if id_produto:
        venda.id_produto = id_produto
    if valor_total:
        venda.valor_total = valor_total
    db.session.commit()
    return venda

def deletar_venda(id_pedido):
    venda = Venda.query.get(id_pedido)
    if not venda:
        return None
    db.session.delete(venda)
    db.session.commit()
    return venda


