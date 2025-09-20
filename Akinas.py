import random


def pegaUmaPerguntaAleatoria(perguntas_por_animal):
    animal_nome = random.choice(list(perguntas_por_animal.keys()))
    perguntas = perguntas_por_animal[animal_nome]
    indice_pergunta = random.randrange(len(perguntas))
    pergunta_aleatoria = perguntas[indice_pergunta]

    print(f"Pergunta aleatória: {pergunta_aleatoria}")
    
    return [pergunta_aleatoria,animal_nome]


def removePerguntasDosAnimais(perguntas_por_animal,pergunta_feita):
    for index in perguntas_por_animal:
  
        if pergunta_feita in perguntas_por_animal[index]:
            perguntas_por_animal[index].remove(pergunta_feita)

    
def removeAnimaisBaseadoNaPergunta(animal, pergunta_do_animal, lista_de_animais):
    
    lista_de_animais.pop(animal)

    animais_para_remover = []
    for index in list(lista_de_animais.keys()):
        if pergunta_do_animal in lista_de_animais[index]:
            animais_para_remover.append(index)

    for index in animais_para_remover:

        lista_de_animais.pop(index)
    return lista_de_animais


perguntas_por_animal = {
    "Macaco": [
        "É mamífero?",
        "Tem cauda?",
        "É herbivoro?",
        "Vive em árvores?",
        "Usa a cauda para se equilibrar?",
        "É famoso por sua inteligência",
        "Vive em grupos?",
    ],
    "Leão": [
        "É mamífero?",
        "Tem juba?",
        "Tem cauda?",
        "É carnívoro?",
        "Vive na savana?",
    ],
    "Elefante": [
        "É mamífero?",
        "Tem tromba?",
        "Tem cauda?",
        "É de grande porte?",
        "É herbivoro?",
    ],
    "Papagaio": [
        "É uma ave?",
        "Tem penas coloridas?",
        "Sabe imitar sons?",
        "Vive em árvores?",
        "Consegue cantar?",
    ],
    "Tartaruga": [
        "É um réptil?",
        "Tem casco?",
        "Anda devagar?",
        "Vive na terra e na água?",
        "Vive por muito tempo?"
    ]
}

ganhou = False
tentativas = 0




while ganhou == False:   

    if len(perguntas_por_animal) == 1:
        
        for animal in perguntas_por_animal:
            print(f"O animal é: {animal}")
        print("tentativas feitas: "+ str(tentativas))
        ganhou= True
        break
        
    index = pegaUmaPerguntaAleatoria(perguntas_por_animal)

    player = int(input("1)Sim\n2)Não"))

    if player == 1:
        ##removePerguntasDosAnimais(perguntas_por_animal,index[0])
        print("Certo estou adivinhando ainda")
    else:
        perguntas_por_animal =removeAnimaisBaseadoNaPergunta(index[1],index[0],perguntas_por_animal)
        removePerguntasDosAnimais(perguntas_por_animal,index[0])
        
    
    tentativas = tentativas +1