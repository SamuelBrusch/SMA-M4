import heapq

# ==============================
# GERADOR PSEUDO ALEATORIO
# ==============================

a = 1664525
c = 1013904223
M = 2**32

seed = 123456
random_count = 0
MAX_RANDOM = 100000


def NextRandom():
    global seed, random_count

    if random_count >= MAX_RANDOM:
        return None

    seed = (a * seed + c) % M
    random_count += 1

    return seed / M


# ==============================
# EVENTOS
# ==============================

CHEGADA = 0
SAIDA = 1


# ==============================
# SIMULADOR
# ==============================

def simular(servidores, capacidade, chegada_min, chegada_max,
            atendimento_min, atendimento_max):

    global random_count

    random_count = 0

    tempo_global = 0.0
    fila = 0
    em_atendimento = 0
    perdas = 0

    tempos = [0.0] * (capacidade + 1)

    eventos = []

    def agenda(tempo, tipo):
        heapq.heappush(eventos, (tempo, tipo))

    def proximo_evento():
        return heapq.heappop(eventos)

    def tempo_chegada():
        r = NextRandom()
        if r is None:
            return None
        return chegada_min + (chegada_max - chegada_min) * r

    def tempo_atendimento():
        r = NextRandom()
        if r is None:
            return None
        return atendimento_min + (atendimento_max - atendimento_min) * r

    # Primeiro cliente chega no tempo 2.0
    agenda(2.0, CHEGADA)

    tempo_anterior = 0

    while random_count < MAX_RANDOM:

        if not eventos:
            break

        tempo, tipo = proximo_evento()

        tempos[fila] += tempo - tempo_anterior

        tempo_anterior = tempo
        tempo_global = tempo

        # ======================
        # CHEGADA
        # ======================

        if tipo == CHEGADA:

            intervalo = tempo_chegada()
            if intervalo is not None:
                agenda(tempo_global + intervalo, CHEGADA)

            if fila < capacidade:
                fila += 1

                if em_atendimento < servidores:
                    em_atendimento += 1

                    atendimento = tempo_atendimento()
                    if atendimento is not None:
                        agenda(tempo_global + atendimento, SAIDA)

            else:
                perdas += 1

        # ======================
        # SAIDA
        # ======================

        else:

            fila -= 1
            em_atendimento -= 1

            if fila >= servidores:
                em_atendimento += 1

                atendimento = tempo_atendimento()
                if atendimento is not None:
                    agenda(tempo_global + atendimento, SAIDA)

    # ==============================
    # RESULTADOS
    # ==============================

    print("\n==============================")
    print(f"G/G/{servidores}/{capacidade}")
    print("==============================")

    for i in range(capacidade + 1):
        prob = tempos[i] / tempo_global
        print(f"{i} clientes: {tempos[i]:.4f} ({prob*100:.2f}%)")

    print("\nPerdas:", perdas)
    print("Tempo Global:", tempo_global)
    print("==============================\n")


# ==============================
# EXECUÇÃO
# ==============================

def main():

    # G/G/1/5
    simular(
        servidores=1,
        capacidade=5,
        chegada_min=2,
        chegada_max=5,
        atendimento_min=3,
        atendimento_max=5
    )

    # G/G/2/5
    simular(
        servidores=2,
        capacidade=5,
        chegada_min=2,
        chegada_max=5,
        atendimento_min=3,
        atendimento_max=5
    )


if __name__ == "__main__":
    main()