import crud
from livro import Livro
import storage

def cadastrar():
    livros = storage.carregar()

    titulo = input("Titulo: ")
    autor = input("Autor: ")
    ano = input("Ano: ")

    # Correção: Era 'l' (letra), agora é '1' (número)
    novo_id = 1 if not livros else livros[-1].id + 1

    livro = Livro(novo_id, titulo, autor, ano)
    livros.append(livro)

    storage.salvar(livros)
    print("\n--- Livro Cadastrado com Sucesso ---\n")

def consultar():
    livros = storage.carregar()

    if not livros:
        print("Nenhum livro cadastrado.\n")
        return
    
   
    print("\nLista de Livros:\n")
    print(f"{'ID':<4} | {'Titulo':<20} | {'Autor':<15} | {'Ano':<5}")
    print("-" * 60)

    for l in livros:
        
        print(f"{l.id:<4} | {l.titulo:<20} | {l.autor:<15} | {l.ano:<5}") 
    
    print("-" * 60 + "\n")

def excluir():
    livros = storage.carregar()

    if not livros:
        print(" Nenhum livro para excluir.\n")
        return
    
    consultar()
    
    try:
        id_excluir = int(input("Digite o ID do livro que deseja excluir: "))
    except ValueError:
        print("ID Inválido (insira um número).\n")
        return
    
    
    novos = [l for l in livros if l.id != id_excluir]

    if len(novos) == len(livros):
        print("Livro não encontrado.\n")
    else:
        storage.salvar(novos)
        print("--- Excluído com sucesso! ---\n")
def menu():
    while True:
        print("==== SISTEMA DE LIVROS ====")
        print("1 - Cadastrar")
        print("2 - Consultar")
        print("3 - Excluir")
        print("4 - Sair")

        op = input("Escolha: ")

        if op == "1":
            crud.cadastrar()
        elif op == "2":
            crud.consultar()
        elif op == "3":
            crud.excluir()
        elif op == "4":
            print("Saindo...")
            break
        else:
            print("Opção Inválida")

menu()