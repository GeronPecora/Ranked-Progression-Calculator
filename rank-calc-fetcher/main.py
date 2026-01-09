''' 2. Desafio feito para quando o Jogador não sabe a quantidade de partidas. 
    O sistema irá buscar para achar o usuário referente. 
    Neste programa iremos dar de exemplo apenas 3 usuários: KingMord, Rick137 e Jak3fromBr'''



from database import users_db

print('Seja bem-vindo para saber a progressão do seu rank. \nDe acordo com as suas vitórias e derrotas vamos definir as suas habilidades. \nBoa sorte!')

def search_username():
    username = input('Qual o nome de usuário do jogador? ')

    if username in users_db:
        dados = users_db[username]
        print(f"\nUsuário encontrado!")
        print(f"Username: {username}")
        print(f"Vitórias: {dados['wins']}")
        print(f"Partidas Totais: {dados['matches']}")
        print(f"Rank: {dados['rank']}")
    else:
        print("\nErro: Usuário não encontrado no sistema.")

search_username()


