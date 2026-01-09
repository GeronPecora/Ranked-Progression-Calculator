''' 1. Desafio feito para quando o Jogador já sabe o número de partidas e vitórias. '''



print('Seja bem-vindo para saber a progressão do seu rank. \nDe acordo com as suas vitórias e derrotas vamos definir as suas habilidades. \nBoa sorte!')

match = int(input('Quantas partidas você ja teve? '))

while True:
    winCount = int(input('Quantas partidas você ganhou? '))
    if winCount == 0:
        print("Jogue e ganhe algumas partidas para descobrir o seu rank!")
        break
    else: 
        break

defeatCount = match - winCount

def rank_calculator(winCount):
    if winCount == 0:
        return 'Sem rank definido'

    elif winCount <= 10:
        return 'Ferro'

    elif winCount <= 20:
        return 'Bronze'

    elif winCount <= 50:
        return 'Prata'

    elif winCount <= 80:
        return 'Ouro'

    elif winCount <= 90:
        return 'Diamante'

    elif winCount <= 100:
        return 'Lendário'

    else:
        return 'Imortal'
    
rank = rank_calculator(winCount)

print(f'O Herói tem de saldo {winCount} vitórias e {defeatCount} derrotas, e está no nível de {rank}.')


