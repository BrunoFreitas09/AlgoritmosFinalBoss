
def p01():
    '''
    Essa função calcula o consumo de água com base na leitura anterior e na leitura atual do medidor.
    O usuário deve fornecer os valores de leitura anterior e atual, e a função retornará o consumo de água.
    '''
    # Solução proposta para o Problema 1 - Consumo de Água

    #anterior = int(input() -- Aqui temos o erro do parenteses não ter sido fechado e esta faltando fazer ao usuário a pergunta do que ele deve digitar
    #atual = float(input()) -- Aqui também falta a pergunta para o usuário e o tipo da variável esta errado

    anterior = int(input("Digite a leitura anterior do medidor de água: "))
    atual = int(input("Digite a leitura atual do medidor de água: "))

    #consumo = anterior - atual -//-- O enunciado do problema pede para calcular o consumo de água, que é a diferença entre a leitura atual e a leitura anterior. Portanto, a operação correta é atual - anterior.
    consumo = atual - anterior

    #print(consumos) -- Aqui o nome da variável estava errado, o correto é consumo. E a operação de subtração estava invertida, o correto é atual - anterior.
    print(consumo)


def p02():
    '''
    Função utilizada para calcular o valor do frete de entregas com base na tarifa fixa, peso da entrega e valor por quilograma.
    REGRA DE NEGÓCIO: FORMULA: frete = tarifa fixa + (peso × valor por quilograma)

    - tarifa (float): Tarifa fixa do frete.
    - peso (float): Peso da entrega em quilogramas.
    - valor (float): Valor por quilograma do frete.
    '''

    # Solução proposta para o Problema 2 - Frete de Entregas

    #tarifa = float(input()) -- Falta a pergunta para o usuário
    #peso = float(input()) -- Falta a pergunta para o usuário
    #valor = float(input() -- Aqui o parêntese não foi fechado e falta a pergunta para o usuário

    tarifa = float(input("Digite a tarifa fixa do frete: "))
    peso = float(input("Digite o peso da entrega em quilogramas: "))
    valor = float(input("Digite o valor por quilograma do frete: "))

    #frete = tarifa + peso + valor -- Aqui a fórmula estava errada, o correto é tarifa + (peso * valor)
    frete = tarifa + (peso * valor)

    #print(f"{total:.2f}") -- Aqui o nome da variável estava errado, o correto é frete.
    print(f"{frete:.2f}")


def p03():
    """
    Método para classificar a qualidade do ar com base no índice de qualidade do ar fornecido pelo usuário.

    iqa (int): Índice de qualidade do ar fornecido pelo usuário.
    """

    # Solução proposta para o Problema 3 - Classificação da Qualidade do Ar

    #iqa = int(input()) -- Aqui falta a pergunta para o usuário
    iqa = int(input("Digite o índice de qualidade do ar: "))

    #if iqa <= 50 -- Aqui esta faltando o dois pontos no final da linha
    if iqa <= 50:
        print("Boa")

    #if iqa < 100: -- Aqui a condição estava errada, o correto é iqa <= 100 e usar o elif para não precisar verificar a condição novamente
    elif iqa <= 100:
        print("Moderada")

    #if iqa <= 150: -- Aqui a condição estava errada, o correto é iqa <= 150 e usar o elif para não precisar verificar a condição novamente
    elif iqa <= 150:
        print("Ruim")

    else:
        print("Muito ruim")


def p04():
    """
    Funcao usada para verificar o total de veículos estacionados em um estacionamento, bem como a quantidade de bicicletas e automóveis.
    n (int): qtdVeiculos
    moto(int): qtdmotos
    auto(int): qtdauto
    """

    # Solução proposta para o Problema 4 - Controle de Estacionamento

    #n = int(input()) -- Aqui falta a pergunta para o usuário
    n = int(input("Digite o número total de veículos estacionados: "))

    moto = 0
    auto = 0

    #for i in range( n ) --Faltando os dois pontos
    for i in range(n):

        #t = input() -- Aqui falta a pergunta para o usuário
        t = input("Digite o tipo de veículo (m para moto, a para automóvel): ").lower()

        #if t = "m" --Faltando um sinal de igual para ser uma comparação
        if t == "m":
            moto += 1

        #else: -- aqui acabaria caindo tudo o que não é moto. precisa ser um elif
        elif t == "a":

            #auto =+ 1 -- Aqui o operador de incremento estava invertido, o correto é auto += 1
            auto += 1

    #print(total) total não existe. seu equivalente aqui seria o n. e também ele está apenas jogando a info para o usuário sem explicar o que ela é
    # print(moto) -- Não explica o que o valor é para o usuário
    # print(auto) -- Não explica o que o valor é para o usuário
    print(f"Quantidade de veiculos que passaram: {n}")
    print(f"A quantidade de automoveis: {auto}")
    print(f"A quantidade de motos: {moto}")


def p05():
    '''
    Metodo usado para pegar mostrar as tempMax, tempMin e media da temp durante a semana
    n(int): quantidade de dias
    temps(float): temperatura de tais dias (n)
    '''
    # Solução proposta para o Problema 5 - Monitoramento Climático

    #n=int(input()) -- Não informa o usuário o que ele deve digitar
    n = int(input("Informe em quantos dias serão medidos a temperatura"))

    #temps = list(map(float, input().split())) -- Não fechou parenteses >:(

    temps = list(map(float, input().split()))

    #for i in range( n ): -- código sem utilidade
    #    temps[i] -- código sem utilidade

    #maior = temps[1] -- começando pelo indice errado, o correto é começar pelo indice 0
    maior = temps[0]

    menor = temps[0]
    soma = 0

    for t in temps:

        #if t < maior: -- sinal errado
        if t > maior:
            maior = t

        if t < menor:
            menor = t

        #soma =+ t -- O operador estava invertido, o correto é soma += t
        soma += t

    # print(f"{maior:.1f}") -- Não explicou o valor para o usuário
    # print(f"{menor:.1f}") -- Não explicou o valor para o usuário
    # print(f"{soma/n:.2f}") -- Não explicou o valor para o usuário
    print(f"Maior temperatura: {maior:.1f}")
    print(f"Menor temperatura: {menor:.1f}")
    print(f"Media das temperaturas: {soma/n:.2f}")


def p06():
    '''
    Metodo usado para mapear areas verdes
    n (int): Número de linhas do mapa.
    m (int): Número de colunas do mapa.
    mapa (list): Lista que representa o mapa, onde cada elemento é uma linha do mapa.
    cont (int): Contador para contar o número de áreas verdes no mapa.
    '''

    # Solução proposta para o Problema 6 - Mapa de Áreas Verdes

    # A instrução abaixo lê dois valores digitados em uma única
    # linha da entrada, separados por espaços (split), usa o "map"
    # para converter cada valor da linha para o tipo int
    # (número inteiro) e armazena cada um deles, na mesma ordem,
    # em uma das variáveis do lado esquerdo da atribuição.

    #n, m = map(int, input().split() -- Errado, pois o parêntese não foi fechado e falta a pergunta para o usuário
    n, m = map(int, input("Digite o número de linhas e colunas do mapa, separados por espaço: ").split())

    cont = 0
    mapa = []

    for i in range(n):

        #linha = input() -- Aqui falta a pergunta para o usuário esta faltando declara a linha como um vetor e esta lendo apenas um valor da linha, sem considerar coluna.
        #Também não esta separando cada caracter

        linha = input(f"Digite a linha {i + 1} do mapa (use 'V' para áreas verdes e 'C' para áreas não verdes): ").upper()

        mapa.append(linha)

    #for i in range( m ): -- Logica invertida entre n e m
    #    for j in range( n ): -- Logica invertida entre n e m
    for i in range(n):
        for j in range(m):

            if mapa[i][j] == "V":
                cont += 1

    #print(contagem) contagem não existe. seu equivalente aqui seria o cont. e também ele está apenas jogando a info para o usuário sem explicar o que ela é
    print(f"Quantidade de áreas verdes no mapa: {cont}")


# ============================================================
# EXERCÍCIO 7 - SISTEMA DE BIBLIOTECA
# ============================================================

#-- Funcões secundárias:

#def disponivel(total, emp) -- Faltando os dois pontos e recebendo os parâmetros invertidos
def disponivel(total, emp):

    #return emp <= total -- se a quantia emprestada for igual a disponivel então não vamos ter livros disponiveis!
    return emp < total


# Função principal do exercício
def p07():
    '''
    Método usado para verificar quais livros possuem exemplares disponíveis.
    Caso nenhum livro possua exemplares disponíveis, uma mensagem será exibida.
    '''

    #n = int(input()) -- Faltando o texto de pergunta para o usuário
    n = int(input("Informe o número de livros desejados: "))

    achou = False

    for i in range(n):

        # titulo = input() -- Faltando o texto de pergunta para o usuário
        # total = int(input()) -- Faltando o texto de pergunta para o usuário
        # emp = int(input()) -- Faltando o texto de pergunta para o usuário

        titulo = input("Informe o titulo do livro: ")
        total = int(input("Informe a quantia total de livros: "))
        emp = int(input("Informe aqui a quantia emprestada desse livro: "))

        # A função recebe primeiro o total e depois a quantidade emprestada.
        if disponivel(total, emp):

            #print(total) -- O enunciado pede o titulo do livro
            print(titulo)
            achou = True

    # A mensagem deve aparecer quando nenhum livro estiver disponível.
    #if achou -- A condição estava invertida
    if not achou:
        print("Nenhum livro disponível")


# ============================================================
# EXERCÍCIO 8 - PLANEJAMENTO DE ROTAS DE ÔNIBUS
# ============================================================

#-- Funções secundárias:

def ler_matriz(l, p):
    """
    Função utilizada para ler os dados das linhas de ônibus.

    l (int): quantidade de linhas.
    p (int): quantidade de paradas.
    """

    mat = []

    #for i in range(l) -- Faltando os dois pontos
    for i in range(l):
        mat.append(list(map(int, input().split())))

    return mat


def total_linha(v):
    """
    Função utilizada para calcular o total de passageiros de uma linha.

    v (list): passageiros registrados em cada parada.
    """

    s = 0

    for x in v:

        #s =+ x -- operador invertido, o correto é s += x
        s += x

    return s


def melhor(mat):
    """
    Função utilizada para determinar a linha que transportou mais passageiros.

    mat (list): matriz contendo os passageiros de cada linha.
    """

    idx = 0
    maior = total_linha(mat[0])

    for i in range(1, len(mat)):

        t = total_linha(mat[i])

        #if t < maior -- condição invertida, pois precisamos encontrar a maior quantidade.
        if t > maior:
            maior = t
            idx = i

    return idx, maior


# Função principal do exercício
def p08():
    """
    Função principal responsável por descobrir qual linha de ônibus
    transportou a maior quantidade de passageiros.
    """

    l, p = map(int, input().split())

    #mat = ler_matriz(p, l) -- Os parâmetros estavam invertidos.
    # O primeiro parâmetro é a quantidade de linhas e o segundo
    # é a quantidade de paradas.
    mat = ler_matriz(l, p)

    linha, total = melhor(mat)

    #print(linhas) -- A variável linhas não existe, o correto é linha.
    # Como o índice começa em 0, adicionamos 1 para mostrar
    # a primeira linha como linha 1.
    print(linha + 1)

    print(total)


# ==================
# PRINCIPAL DO CORE
# ==================

exercicio = int(input("Digite o número do exercício (1 a 8): "))

match exercicio:
    case 1:
        p01()

    case 2:
        p02()

    case 3:
        p03()

    case 4:
        p04()

    case 5:
        p05()

    case 6:
        p06()

    case 7:
        p07()

    case 8:
        p08()