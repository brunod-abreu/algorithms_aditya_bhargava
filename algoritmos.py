def pesquisa_binaria(lista, item):
    baixo = 0
    alto = len(lista) - 1
    while baixo != alto:
        meio = int((baixo + alto) / 2)
        print(meio)
        chute = lista[meio]
        if chute == item:
            return meio
        if chute > item:
            alto = meio - 1
        else:
            baixo = meio + 1

    return None

pesquisa_binaria([2,3,4,5,6,7,8,9,10], 3)