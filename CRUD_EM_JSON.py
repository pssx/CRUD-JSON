import json
import os

ARQUIVO = "usuarios.json"

def carregar_usuarios():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

def listar_usuarios(usuarios):
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return
    print("\nLista de Usuários:")
    for i, u in enumerate(usuarios, start=1):
        print(f"{i}. {u['nome']} | Email: {u['email']} | Idade: {u['idade']}")

def criar_usuario(usuarios):
    nome = input("Nome: ").strip()
    email = input("Email: ").strip()
    idade = input("Idade: ").strip()

    usuario = {"nome": nome, "email": email, "idade": idade}
    usuarios.append(usuario)
    salvar_usuarios(usuarios)
    print("Usuário cadastrado com sucesso!")

def atualizar_usuario(usuarios):
    listar_usuarios(usuarios)
    if not usuarios:
        return
    try:
        idx = int(input("Digite o número do usuário que deseja atualizar: ")) - 1
        if idx < 0 or idx >= len(usuarios):
            print("Usuário inválido.")
            return

        usuario = usuarios[idx]
        print(f"Atualizando {usuario['nome']} (deixe vazio para não alterar)")

        nome = input(f"Novo nome [{usuario['nome']}]: ").strip()
        email = input(f"Novo email [{usuario['email']}]: ").strip()
        idade = input(f"Nova idade [{usuario['idade']}]: ").strip()

        if nome:
            usuario["nome"] = nome
        if email:
            usuario["email"] = email
        if idade:
            usuario["idade"] = idade

        salvar_usuarios(usuarios)
        print("Usuário atualizado com sucesso!")

    except ValueError:
        print("Entrada inválida.")

def deletar_usuario(usuarios):
    listar_usuarios(usuarios)
    if not usuarios:
        return
    try:
        idx = int(input("Digite o número do usuário que deseja deletar: ")) - 1
        if idx < 0 or idx >= len(usuarios):
            print("Usuário inválido.")
            return
        usuario = usuarios.pop(idx)
        salvar_usuarios(usuarios)
        print(f"Usuário {usuario['nome']} deletado com sucesso!")

    except ValueError:
        print("Entrada inválida.")

def main():
    usuarios = carregar_usuarios()

    while True:
        print("\n=== SISTEMA DE CADASTRO DE USUÁRIOS ===")
        print("1. Listar usuários")
        print("2. Cadastrar usuário")
        print("3. Atualizar usuário")
        print("4. Deletar usuário")
        print("5. Sair")

        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            listar_usuarios(usuarios)
        elif opcao == "2":
            criar_usuario(usuarios)
        elif opcao == "3":
            atualizar_usuario(usuarios)
        elif opcao == "4":
            deletar_usuario(usuarios)
        elif opcao == "5":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
