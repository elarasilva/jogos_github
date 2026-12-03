def jogo_adivinhação():
    print(
        "Olá! Seja bem-vindo ao jogo de adivinhação feito por Elara Silva! Espero que se divirta muito :)"
    )


def numero_pc(x):
    import random

    pc = random.randint(1, x)
    return pc


def numero_jogador(x, y):
    jogador_tentativa = input(f"digite a sua tentativa no intervalo de {x} a {y}")
    return jogador_tentativa
