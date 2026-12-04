def numero_pc(x):
    import random

    pc = random.randint(1, x)
    return pc


def numeros_pcs(x, quantidade):
    import random

    pcs = sorted(random.sample(range(1, x + 1)), quantidade)
    return pcs


def numero_jogador(x, y):
    jogador_tentativa = input(f"digite a sua tentativa no intervalo de {x} a {y}")
    return jogador_tentativa


def numeros_jogador(lista, tentativa):
    if tentativa in lista:
        return True


def teste_tipagem(entrada):
    try:
        valor = entrada()
        return valor
    except ValueError:
        print("o valor digitado está incorreto, por gentileza digite um valor aceito!")


def jogo_adivinhação():
    print(
        "Olá! Seja bem-vindo ao jogo de adivinhação feito por Elara Silva! Espero que se divirta muito :)"
    )
