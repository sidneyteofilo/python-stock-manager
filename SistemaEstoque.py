estoque = []

def menu():
    print("========== SISTEMA DE ESTOQUE ==========")
    print("")
    print("[1] Cadastrar produto")
    print("[2] Listar produtos")
    print("[3] Buscar produto")
    print("[4] Remover produto")
    print("[5] Total de produtos")
    print("[6] Sair")
    print("")

def cadastrar_produto(estoque):
    produto = input("Digite seu produto: ").strip()
    if produto == "":
        print("O nome do produto não pode estar vazio.")
    elif produto in estoque:
        print("O produto já está na lista.")
    else:
        estoque.append(produto)
        print(f"O produto {produto} foi cadastrado com sucesso.")
    
def listar_produto(estoque):
    if len(estoque) == 0:
        print("A lista está vazia. Adicione produtos para prosseguir.")
    else:
        for produto in estoque:
            print(f"- {produto}")
    
def buscar_produto(estoque):
    busca = input("Informe o produto que você deseja buscar na lista: ").strip()
    if busca in estoque:
        print(f"{busca} está na lista de produtos.")
    else:
        print(f"{busca} não está na lista de produtos.")

def remover_produto(estoque):
    remove = input("Informe o produto que você deseja remover da lista: ").strip()
    if remove in estoque:
        estoque.remove(remove)
        print(f"{remove} foi removido.")
    else:
        print(f"{remove} não está na lista de produtos.")

def total_produtos(estoque):
   return len(estoque)

while True:
    menu()
    opc = input("Escolha uma opção: ")

    if opc == "1":
        cadastrar_produto(estoque)
    elif opc == "2":
        listar_produto(estoque)
    elif opc == "3":
        buscar_produto(estoque)
    elif opc == "4":
        remover_produto(estoque)
    elif opc == "5":
        total = total_produtos(estoque)
        print(f"Total de produtos: {total}")
    elif opc == "6":
        print("Você desejou sair.")
        break
    else:
        print(f"O comando {opc} ainda não foi implementado.")








