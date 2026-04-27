
items = []
descontos = []
carrinho = []
codes = [
    "XPO1P",
    "XSO2Y",
    "QLOU9",
]

class Item :
    def __init__(self, id, value, name, type_item = "physical"):
        self.value = value
        self.id = id
        self.name = name
        self.type_item = type_item


def digital_discount():
    # Todos os produtos digitais tem um desconto de 10%
    for item in carrinho:
        item.value = item.value - item.value/10

def cupon_code(code):
    if code in codes:
        for item in carrinho:
            item.value = max(item.value-10, 0)
 

def list_itens():
    for item in items:
        print(f"id: {item.id} | name: {item.name} | valor: R$ {item.value} | tipo: {item.type_item}")
    return

def inserir_item(value, name, type_item):
    item = Item(len(items),value, name, type_item)
    items.append(item)

def chose_itens():
    print("Escolha o item desejado pelo ID: ")
    list_itens()
    item_id = int(input())
    found = False
    for item in items:
        if item.id == item_id:
            carrinho.append(item)
            found = True
            break
    if found == False:
        print("Item inexistente")
    return

def list_car():
    print("Produtos do carrinho")
    for item in carrinho:
        print(f"id: {item.id} | name: {item.name} | valor: R$ {item.value} | tipo: {item.type_item}")
    return



def apple_cupons():
    print("Escolha um cupon: ")
    print("1 - Desconto de cupons digitais")
    print("2 - Cupon de fifilado")
    print("3 - Não quero cupon")
    op = int(input())
    match op:
        case 1:
            digital_discount()
        case 2:
            cupon = input("Insira cupon: ")
            cupon_code(cupon)
        case 3:
            return
        case _:
            return



def close_car():
    total = 0;
    for item in carrinho:
        total += item.value
    
    print(f"SUbtotal: R$ {total}")
    apple_cupons()
    print("Pagar")
    carrinho.clear()
    return

def start() :
    while True:
        print("Escolha uma alternativa: ")
        print("1 - Escolher item")
        print("2 - Fechar carrinho")
        print("3 - Inserir Item")
        print("4 - Listar carrinho")
        print("5 - Sair")
        op = int(input())

        match op:
            case 1:
                chose_itens()
            case 2:
                close_car()
            case 3:
                name = input("Nome do item: ")
                print("Escolha uma opção: ")
                print("1 - Produto Físico")
                print("2 - Produto Digital")
                is_digital = int(input())
                if is_digital == 1:
                    type_item = "physical"
                else: 
                    type_item = "digital"
                print("3 - Insira o valor do produto: ")
                value = float(input())
                inserir_item(value, name, type_item)
            case 4:
                list_car()
            case 5:
                return
            case _:
                print("Escolha um estado válido")



start()