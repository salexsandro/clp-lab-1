import random

items = []
carrinho = []
descontos = 0

# Cupons de afiliado (R$ 10 de desconto)
codes = [
    "XPO1P",
    "XSO2Y",
    "QLOU9",
]

# Novos cupons promocionais (20% de desconto)
promo_codes = [
    "PROMO20",
    "NATAL20"
]

class Item:
    def __init__(self, id, value, name, type_item="physical"):
        self.value = value
        self.id = id
        self.name = name
        self.type_item = type_item


def digital_discount():
    global descontos
    # Todos os produtos digitais tem um desconto de 10%
    aplicado = False
    for item in carrinho:
        if item.type_item == "digital":
            desconto = item.value * 0.10
            item.value -= desconto
            descontos += desconto
            aplicado = True
            
    if aplicado:
        print("[SUCESSO] Desconto de 10% aplicado aos produtos digitais!")
    else:
        print("[AVISO] Nenhum produto digital no carrinho para receber este desconto.")

def cupon_code(code):
    global descontos
    # Aplica um cupom de 10 reais
    if code in codes:
        for item in carrinho:
            # Garante que o desconto não deixe o valor negativo
            desconto = min(item.value, 10) 
            item.value -= desconto
            descontos += desconto
        print("[SUCESSO] Cupom de afiliado aplicado com sucesso!")
    else:
        print("[ERRO] Cupom de afiliado inválido.")

# --- NOVO CUPOM ADICIONADO ---
def percent_discount(code):
    global descontos
    # Aplica 20% de desconto em todos os itens do carrinho
    if code in promo_codes:
        for item in carrinho:
            desconto = item.value * 0.20
            item.value -= desconto
            descontos += desconto
        print("[SUCESSO] Cupom promocional de 20% aplicado com sucesso!")
    else:
        print("[ERRO] Cupom promocional inválido.")
# -----------------------------

def list_itens():
    print("\n" + "=" * 50)
    print("                LISTAGEM DOS ITENS                ")
    print("=" * 50)
    if not items:
        print("[INFO] Nenhum item cadastrado no sistema.")
    for item in items:
        print(f"ID: {item.id:02d} | Nome: {item.name:15s} | Valor: R$ {item.value:7.2f} | Tipo: {item.type_item}")
    print("-" * 50)

def inserir_item(value, name, type_item):
    item = Item(len(items), value, name, type_item)
    items.append(item)
    print(f"\n[SUCESSO] Item '{name}' cadastrado com sucesso!")

def chose_itens():
    print("\n" + "=" * 50)
    print("               ADICIONAR AO CARRINHO              ")
    print("=" * 50)
    list_itens()
    
    if len(items) == 0:
        return
        
    try:
        item_id = int(input("Escolha o item desejado pelo ID: "))
    except ValueError:
        print("[ERRO] Entrada inválida. Digite um número.")
        return

    found = False
    for item in items:
        if item.id == item_id:
            # Cria uma cópia para o carrinho para não alterar o preço original da loja
            novo_item_carrinho = Item(item.id, item.value, item.name, item.type_item)
            carrinho.append(novo_item_carrinho)
            found = True
            print(f"[SUCESSO] Item '{item.name}' adicionado ao carrinho!")
            break
            
    if not found:
        print("[ERRO] Item inexistente.")

def list_car():
    print("\n" + "=" * 50)
    print("               PRODUTOS DO CARRINHO               ")
    print("=" * 50)
    if not carrinho:
        print("[INFO] O carrinho está vazio.")
    for item in carrinho:
        print(f"ID: {item.id:02d} | Nome: {item.name:15s} | Valor: R$ {item.value:7.2f} | Tipo: {item.type_item}")
    print("-" * 50)


def apply_cupons():
    print("\n" + "=" * 50)
    print("                  APLICAR CUPONS                  ")
    print("=" * 50)
    print("1 - Desconto de produtos digitais (10%)")
    print("2 - Cupom de afiliado (R$ 10,00 off por item)")
    print("3 - Cupom promocional (20% off no carrinho todo)")
    print("4 - Não quero cupom")
    print("-" * 50)
    
    try:
        op = int(input("Escolha uma opção: "))
    except ValueError:
        print("[ERRO] Opção inválida.")
        return

    match op:
        case 1:
            digital_discount()
        case 2:
            cupon = input("Insira o cupom de afiliado: ")
            cupon_code(cupon)
        case 3:
            cupon = input("Insira o cupom promocional (Ex: PROMO20): ")
            percent_discount(cupon)
        case 4 | _:
            print("[INFO] Nenhum cupom aplicado.")
            return

def close_car():
    global descontos
    
    if not carrinho:
        print("\n[AVISO] O carrinho está vazio. Adicione itens antes de fechar.")
        return
        
    apply_cupons()
    
    total = 0
    frete = 0
    for item in carrinho:
        total += item.value
        if item.type_item == "physical":
            frete += random.randrange(0, 100)
            
    print("\n" + "=" * 50)
    print("                 RESUMO DA COMPRA                 ")
    print("=" * 50)
    print(f"Subtotal com descontos : R$ {total:7.2f}")
    print(f"Total economizado      : R$ {descontos:7.2f}")
    print(f"Frete                  : R$ {frete:7.2f}")
    print("-" * 50)
    print(f"TOTAL A PAGAR          : R$ {total + frete:7.2f}")
    print("=" * 50)
    
    # Limpa o carrinho e reseta os descontos para a próxima compra
    carrinho.clear()
    descontos = 0
    print("[SUCESSO] Compra finalizada com sucesso!")

def start():
    while True:
        print("\n" + "=" * 50)
        print("                  MENU PRINCIPAL                  ")
        print("=" * 50)
        print("1 - Escolher item para o carrinho")
        print("2 - Fechar carrinho")
        print("3 - Inserir novo item no sistema")
        print("4 - Listar carrinho")
        print("5 - Listar itens do sistema")
        print("6 - Sair")
        print("-" * 50)
        
        try:
            op = int(input("Escolha uma alternativa: "))
        except ValueError:
            print("[ERRO] Entrada inválida. Digite um número válido.")
            continue

        match op:
            case 1:
                chose_itens()
            case 2:
                close_car()
            case 3:
                print("\n" + "=" * 50)
                print("               CADASTRAR NOVO ITEM                ")
                print("=" * 50)
                name = input("Nome do item: ")
                print("Escolha o tipo do produto: ")
                print("1 - Produto Físico")
                print("2 - Produto Digital")
                
                try:
                    is_digital = int(input("Opção: "))
                    type_item = "digital" if is_digital == 2 else "physical"
                    value = float(input("Insira o valor do produto: R$ "))
                    inserir_item(value, name, type_item)
                except ValueError:
                    print("[ERRO] Valor ou opção inválida. Cadastro cancelado.")
            case 4:
                list_car()
            case 5:
                list_itens()
            case 6:
                print("\n[INFO] Encerrando o sistema... Até logo!")
                break
            case _:
                print("[ERRO] Escolha uma opção válida.")

start()