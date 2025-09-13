''' --------------- Inicio Exercícios 1 ao 15 --------------- '''
''' ----------------- '''
''' Inicio Exercicio 1 '''

cidades = ["Lorena", "Guaratingueta", "Canas", "Aparecida","Cachoeira Paulista",]

for cidade  in cidades:
    print(cidade)

''' Fim Exercicio 1 '''
''' ----------------- '''
''' Inicio Exercicio 2 '''

numex2 = [1,2,3,4,5,6,7,8,9,10]

somaex2 = 0

for i in numex2:
    somaex2 = somaex2 + i

print(somaex2)

''' Fim Exercicio 2 '''
''' ----------------- '''
''' Inicio Exercicio 3 '''

notas = [5,6,2,4,7,8]
contador = 0

for nota in notas:
    if nota >= 7:
        contador += 1

print(f"Total de notas maiores ou iguais a 7: {contador}")

''' Fim Exercicio 3 '''
''' ----------------- '''
''' Inicio Exercicio 4 '''

listaex4 = [2,5,8,12,15,19,20,21]
lista2ex4 = []

for i in listaex4:
    if i % 2 == 0:
        lista2ex4 += [i]

print(lista2ex4)

''' Fim Exercicio 4 '''
''' ----------------- '''
''' Inicio Exercicio 5 '''

palavras4 = ["kaua","e","micael","bonitoes"]

for palavra in palavras4:
    print(f"A palavra {palavra} tem {len(palavra)} caracteres")

''' Fim Exercicio 5 '''
''' ----------------- '''
''' Inicio Exercicio 6 '''

frutasex6 = ["banana", "maça", "pera", "pessego", "mamao"]

for i in frutasex6:
    print(f"Eu gosto de {i}")

''' Fim Exercicio 6 '''
''' ----------------- '''
''' Inicio Exercicio 7 '''

numeros7 = [1,2,3,4,5,6,7]
for numero in numeros7:
    if numero % 3 == 0:
        print(numero)

''' Fim Exercicio 7 '''
''' ----------------- '''
''' Inicio Exercicio 8 '''

numex8 = [2,5,10,23,52,1,95,24,100,11]

maior_numeroex8 = numex2[0]

for numero in numex8:
    if numero > maior_numeroex8:
        maior_numeroex8 = numero

print(maior_numeroex8)

''' Fim Exercicio 8 '''
''' ----------------- '''
''' Inicio Exercicio 9 '''

numeros10 = [12,4,24,54,74,24,88,45,7,101]
menor_numero = numeros10[0]

for numero in numeros10:
    if numero < menor_numero:
        menor_numero = numero
        print("O menor número da lista é:", menor_numero)

''' Fim Exercicio 9 '''
''' ----------------- '''
''' Inicio Exercicio 10 '''

nomesex10 = ["micael", "luis", "diego", "kaua", "soneca"]

nomes_ordernadosex10 = sorted(nomesex10, reverse=True)

for nome in nomes_ordernadosex10:
    print(nome)

''' Fim Exercicio 10 '''
''' ----------------- '''
''' Inicio Exercicio 11 '''

numeros_inteiros = [-5,-4,-3,-2,-1,1,2,3,4,5]
soma_negativos = 0

for numero in numeros_inteiros:
    if numero < 0:
        soma_negativos += numero

print("A soma dos números negativos é:", soma_negativos)

''' Fim Exercicio 11 '''
''' ----------------- '''
''' Inicio Exercicio 12 '''

palavraex12 = ["cachorro","macaco","escola","internet","casa"]

vogaisex12 = "aeiouAEIOU"

total_vogaisex12 = 0

for palavra in palavraex12:
    contador_palavra = 0
    for letra in palavra:
        if letra in vogaisex12:
            contador_palavra += 1
    total_vogaisex12 += contador_palavra
        
print(f"Total de vogais: {total_vogaisex12}")

''' Fim Exercicio 12 '''
''' ----------------- '''
''' Inicio Exercicio 13 '''

listaStrings = ["10", "69", "312", "43", "68"]
listaInteiros = []

for string in listaStrings:
    numero = int(string)
    listaInteiros.append(numero)  

print("Lista original:", listaStrings)
print("Nova lista (números inteiros):", listaInteiros)

''' Fim Exercicio 13 '''
''' ----------------- '''
''' Inicio Exercicio 14 '''

numex14 = [2,15,24,48,12,6,62,9,43,49]

indiceex14 = 0

while indiceex14 < len(numex14):
    if numex14[indiceex14] > 50:
        print(f"Encontrado número maior: {numex14[indiceex14]}")
        break
    print(numex14[indiceex14])
    indiceex14 += 1

''' Fim Exercicio 14 '''
''' ----------------- '''
''' Inicio Exercicio 15 '''

nomes10pessoas = ["Kauã", "Micael", "Diego", "Luís", "Ana", "Maria Eduarda", "Beatriz", "Lucas", "Mariana", "Rafael"]
i = 0

while i < len(nomes10pessoas):
    print(nomes10pessoas[i])  

    if nomes10pessoas[i] == "Ana":
        break
    
    i = i + 1

''' Fim Exercicio 15 '''
''' ----------------- '''
''' --------------- Fim Exercícios 1 ao 15 --------------- '''
''' --------------- ---------------------- --------------- '''
''' ------------- Inicio Exercícios 16 ao 30 ------------- '''
''' ----------------- '''
''' Inicio Exercicio 16 '''

lista_ex16 = [1,2,3,4,5,6,7,8,9,10]

listaimpar_ex16 = []
listapar_ex16 = []

for numero in lista_ex16:
    if numero % 2 == 0:
        listapar_ex16 += [numero]
    else:
        listaimpar_ex16 += [numero]

print(f"Lista de números pares: {listapar_ex16}")
print(f"Lista de números impares: {listaimpar_ex16}")


''' Fim Exercicio 16 '''
''' ----------------- '''
''' Inicio Exercicio 17 '''

palavras5 = ["casa", "carro", "biblioteca", "python", "javascript"]
palavrasContrario = []

for p in palavras5:
    palavra_ao_contrario = p[::-1] 
    palavrasContrario.append(palavra_ao_contrario)

    print("Lista original:", palavras5)
    print("Lista ao contrário:", palavrasContrario)

''' Fim Exercicio 17 '''
''' ----------------- '''
''' Inicio Exercicio 18 '''

lista_ex18 = [2,2,4,4,6,7,7,9,10,11,11,53,54,54,999]
listaunica_ex18 = []

for numero in lista_ex18:
    if numero not in listaunica_ex18:
        listaunica_ex18 += [numero]

print(f"Lista única sem duplicatas: {listaunica_ex18}")

''' Fim Exercicio 18 '''
''' ----------------- '''
''' Inicio Exercicio 19 '''

numerosMedia = [5, 8, 12, 3, 7, 10, 6, 15, 4, 2]
soma_pares = 0
quantidade_pares = 0

for n in numerosMedia:
    if n % 2 == 0:  
        soma_pares = soma_pares + n
        quantidade_pares = quantidade_pares + 1

if quantidade_pares > 0:
    media = soma_pares / quantidade_pares
    print("A média dos números pares é:", media)
else:
    print("Não há números pares na lista.")

''' Fim Exercicio 19 '''
''' ----------------- '''
''' Inicio Exercicio 20 '''

lista_ex20 = [2,55,25,9,12,42,85,18,9,5]

contador5_ex20 = 0

for numero in lista_ex20:
    contador5_ex20 += str(numero).count('5')

print(f"O número '5' aparece {contador5_ex20} vezes na lista")

''' Fim Exercicio 20 '''
''' ----------------- '''
''' Inicio Exercicio 21 '''

nomes5pessoas = ["Ana", "Kauã", "Micael", "Washington", "Wellington"]
nomesMaiores = []

for n in nomes5pessoas:
    if len(n) > 5: 
        nomesMaiores.append(n)

print("Nomes com mais de 5 letras:", nomesMaiores)

''' Fim Exercicio 21 '''
''' ----------------- '''
''' Inicio Exercicio 22 '''

lista_ex22 = [2,4,6,8,10,12,15,17,19,20]
listadobro_ex22 = []

for numero in lista_ex22:
    listadobro_ex22 += [numero * 2] 

print(f"Lista com o dobro dos números: {listadobro_ex22}")

''' Fim Exercicio 22 '''
''' ----------------- '''
''' Inicio Exercicio 23 '''

lista1 = [1, 2, 3, 4, 5]
lista2 = [6, 7, 8, 9, 10]
resultado = []

for n1 in lista1:         
    for n2 in lista2:     
        multiplicacao = n1 * n2
        resultado.append(multiplicacao) 

print("Resultados das multiplicações:", resultado)

''' Fim Exercicio 23 '''
''' ----------------- '''
''' Inicio Exercicio 24 '''

lista_ex24 = ["computador","pedra","gato","arvore","rosa"]
listaupper_ex24 = []

for palavra in lista_ex24:
    listaupper_ex24 += [palavra.upper()]

print(f"Lista com as palavras maiusculas: {listaupper_ex24}")

''' Fim Exercicio 24 '''
''' ----------------- '''
''' Inicio Exercicio 25 '''
 
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for n in numeros:
    print(f"Tabuada do {n}:")

    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
    print()

''' Fim Exercicio 25 '''
''' ----------------- '''
''' Inicio Exercicio 26 '''

lista_ex26 = ["pedra","caderno","jabuti","coelho","microfone","cobertor","banana","academia"]
listasemA_ex26 = []

for palavra in lista_ex26:
    if 'a' not in palavra:
            listasemA_ex26 += [palavra]

print(f"Lista sem palavras com a letra 'a': {listasemA_ex26}")

''' Fim Exercicio 26 '''
''' ----------------- '''
''' Inicio Exercicio 27 '''

numerosMediana = [8, 3, 10, 2, 7, 5, 1, 9, 6, 4]
numerosMediana.sort()

print("Lista ordenada:", numerosMediana)

meio1 = numerosMediana[4]  
meio2 = numerosMediana[5]   
mediana = (meio1 + meio2) / 2

print("A mediana é:", mediana)

''' Fim Exercicio 27 '''
''' ----------------- '''
''' Inicio Exercicio 28 '''

lista_ex28 = [4,5,2,6,19,35,2,8,1,12]
lista_ex28.sort(reverse=True)

print(f"Lista de numero em ordem decrescente")
for numero in lista_ex28:
    print(f"{numero}")

''' Fim Exercicio 28 '''
''' ----------------- '''
''' Inicio Exercicio 29 '''

matriz = [
    [1, 2, 3],
    [4, 5, 6]
]

for linha in matriz:  
    for elemento in linha: 
        print(elemento)

''' Fim Exercicio 29 '''
''' ----------------- '''
''' Inicio Exercicio 30 '''

lista_ex30 = ["Pedra","Macaco","Televisao","Pastor","Elefante","Teclado","Parkour","Pedro"]
contadorP_ex30 = 0

for palavra in lista_ex30:
    if 'P' in palavra:
        contadorP_ex30 += 1

print(f"{contadorP_ex30} palavras começam com a letra 'P'")

''' Fim Exercicio 30 '''
''' ----------------- '''
''' --------------- Fim Exercícios 16 ao 30 --------------- '''
''' --------------- ---------------------- --------------- '''
''' ------------- Inicio Exercícios 31 ao 40 ------------- '''
''' ----------------- '''
''' Inicio Exercicio 31 '''

cidadesEstados = {
    "Lorena":"São Paulo",
    "Belo Horizonte":"Minas Gerais",
    "Penedo":"Rio de Janeiro"
}

for cidade, estado in cidadesEstados.items():
    print(f"Cidade:", cidade, "- Estado: ", estado)

''' Fim Exercicio 31 '''
''' ----------------- '''
''' Inicio Exercicio 32 '''

dicEstudante_ex32 = {
    "nome":"Micael",
    "idade": 20,
    "curso": "ADS",
    "notas": 10
}

for informacoes in dicEstudante_ex32:
    print(f"{informacoes}")

''' Fim Exercicio 32 '''
''' ----------------- '''
''' Inicio Exercicio 33 '''

carro = {
    "marca":"BMW",
    "modelo":"320i",
    "ano":2014,
    "preço":80000
}
for valor in carro.values():  
    print(valor)

''' Fim Exercicio 33 '''
''' ----------------- '''
''' Inicio Exercicio 34 '''

dicProdutos_ex34 = {
    "cadeira":250,
    "mesa":300,
    "sorvete":10,
    "flor":20,
    "caderno":20
}

soma_ex34 = 0

for valor in dicProdutos_ex34.values():
    soma_ex34 += valor

print(f"O valor total dos produtos é: {soma_ex34}")


''' Fim Exercicio 34 '''
''' ----------------- '''
''' Inicio Exercicio 35 '''

nomesIdades = {
    "Ana": 25,
    "Bruno": 30,
    "Carla": 22,
    "Diego": 28,
    "Mariana": 35
}

for nome,idade in nomesIdades.items():
    print("Nome: ", nome, "- Idade:", idade)

''' Fim Exercicio 35 '''
''' ----------------- '''
''' Inicio Exercicio 36 '''

dicNomes_ex36 = {
    "Sebastiao":12992002020,
    "Mariano":12935383546,
    "Neto":12992889052,
    "Ricardo":13987654565,
    "Adrian":12994323546
}
print("\nApenas os nomes da lista: ")
for nome in dicNomes_ex36:
    print(nome)

''' Fim Exercicio 36 '''
''' ----------------- '''
''' Inicio Exercicio 37 '''

cursos = {
    "ADS": "Java",
    "DMD": "Python",
    "GTI": "C++",
    "GPI": "JavaScript"
}
encontradoLinguagem = False 

for linguagem in cursos.values():
    if linguagem == "Python":
        encontrado = True
        break  

if encontrado:
    print("\nO valor 'Python' existe no dicionário!")
else:
    print("\nO valor 'Python' não foi encontrado.")

''' Fim Exercicio 37 '''
''' ----------------- '''
''' Inicio Exercicio 38 '''

dicCidades_ex38 = {
    "São Paulo":12325232,
    "Rio de Janeiro":6747815,
    "Brasília":3055149,
    "Salvador":288669,
    "Fortaleza":268661
}

print("\nCidades com mais de 1 milhão de habitantes:")
for cidade, populacao in dicCidades_ex38.items():
    if populacao > 1000000:
        print (f"{cidade}: {populacao:,} habitantes")

''' Fim Exercicio 38 '''
''' ----------------- '''
''' Inicio Exercicio 39 '''

paisesCapitais = {
    "Argentina": "Buenos Aires",
    "França": "Paris",
    "Japão": "Tóquio",
    "Brasil": "Brasília",
    "Estados Unidos":"Washington"
}
encontradoBrasil = False 

for capital in paisesCapitais.values():
    if capital == "Brasília":
        encontrado = True
        break  

if encontrado:
    print(f"\n{capital}")
else:
    print("\nO valor 'Brasília' não foi encontrado")

''' Fim Exercicio 39 '''
''' ----------------- '''
''' Inicio Exercicio 40 '''

dicFrutas_ex40 = {
    "Banana":"Amarela",
    "Maça":"Vermelho",
    "Manga":"Laranja",
    "Limão":"Verde",
    "Alface":"Verde"
}

novaFruta_ex40 = "Uva"
novaCor_ex40 = "Roxa"

dicFrutas_ex40[novaFruta_ex40] = novaCor_ex40

print("\nDicionário após adicionar nova fruta:")
for fruta, cor in dicFrutas_ex40.items():
    print(f"{fruta}: {cor}")

''' Fim Exercicio 40 '''
''' ----------------- '''
''' --------------- Fim Exercícios 31 ao 40 --------------- '''
''' --------------- ---------------------- --------------- '''
''' ------------- Inicio Exercícios 41 ao 50 ------------- '''
''' ----------------- '''
''' Inicio Exercicio 41 '''

pessoasMais30 = {
    "Ana": 25,
    "Kauã": 32,
    "Micael": 28,
    "Diego": 35,
    "Luis": 90
}
maiores_30 = []

for nome, idade in pessoasMais30.items():
    if idade > 30:
        maiores_30.append(nome)

print("\nPessoas com mais de 30 anos:", maiores_30)

''' Fim Exercicio 41 '''
''' ----------------- '''
''' Inicio Exercicio 42 '''

dicAlunos_ex42 = {
 'João': [8.5, 9.0], 
 'Maria': [7.0, 6.5],
 'Micael': [9.0, 8.5],
 'Joao': [5.0, 4.5]}


print(f"\nMédia dos Alunos:")
for aluno, notas in dicAlunos_ex42.items():

    media = sum(notas) / len(notas)
    
    print(f"{aluno}: Média = {media}")

''' Fim Exercicio 42 '''
''' ----------------- '''
''' Inicio Exercicio 43 '''

frase = "kaua e micael lindos"
frequencia = {}

for letra in frase:
    if letra != " ":  
        if letra in frequencia:
            frequencia[letra] = frequencia[letra] + 1
        else:
            frequencia[letra] = 1

print("\nFrequência das letras:", frequencia)

''' Fim Exercicio 43 '''
''' ----------------- '''
''' Inicio Exercicio 44 '''

listaLivros_ex44 = [
    {"titulo": "Dom Casmurro", "autor": "Machado de Assis"},
    {"titulo": "Memórias Póstumas de Brás Cubas", "autor": "Machado de Assis"},
    {"titulo": "O Cortiço", "autor": "Aluísio Azevedo"},
    {"titulo": "Quincas Borba", "autor": "Machado de Assis"},
    {"titulo": "Iracema", "autor": "José de Alencar"},
    {"titulo": "O Alienista", "autor": "Machado de Assis"},
    {"titulo": "O Guarani", "autor": "José de Alencar"},
    {"titulo": "Helena", "autor": "Machado de Assis"}
]

print(f"\nLivros de Machado de Assis:")
for livro in listaLivros_ex44:
    if livro["autor"] == "Machado de Assis":
        print(f"- {livro["titulo"]}")

''' Fim Exercicio 44 '''
''' ----------------- '''
''' Inicio Exercicio 45 '''

estoque = {
    "Arroz": 15,
    "Feijão": 8,
    "Macarrão": 20,
    "Óleo": 5,
    "Açúcar": 12
}

print("\nEstoque de Produtos:")
for produto, quantidade in estoque.items():
    if quantidade < 10:
        print(produto, "- Estoque baixo!")
    else:
        print(produto, "- Estoque suficiente.")

''' Fim Exercicio 45 '''
''' ----------------- '''
''' Inicio Exercicio 46 '''

dicSalario_ex46 = {
    "Micael": 12000,
    "Diego": 6000,
    "Luis": 6000,
    "Kaua": 10000,
    "Cristovao": 9999999
}

print("\nAplicando aumento de 10%:")
for nome in dicSalario_ex46:
    dicSalario_ex46[nome] = dicSalario_ex46[nome] * 1.10
    print(f"{nome}: Novo salário = R$ {dicSalario_ex46[nome]:,.2f}")


''' Fim Exercicio 46 '''
''' ----------------- '''
''' Inicio Exercicio 47 '''

quadrados = {}

for numero in range(1, 11):
    quadrados[numero] = numero ** 2 

print("\nDicionário de quadrados:", quadrados)

''' Fim Exercicio 47 '''
''' ----------------- '''
''' Inicio Exercicio 48 '''

listaProdutos_ex48 = [
    {"nome": "Smartphone", "preço": 899.90, "disponível": True},
    {"nome": "Tablet", "preço": 450.00, "disponível": False},
    {"nome": "Notebook", "preço": 2500.00, "disponível": True},
    {"nome": "Fone de Ouvido", "preço": 150.00, "disponível": True}
]

print("\nProdutos:")

for produto in listaProdutos_ex48:
    if produto["disponível"]:
        print(f"O produto {produto['nome']} está disponível")
    else:
        print(f"O produto {produto['nome']} está indisponível")

''' Fim Exercicio 48 '''
''' ----------------- '''
''' Inicio Exercicio 49 '''

paises = {
    "Brasil": {"capital": "Brasília", "população": 213000000},
    "Argentina": {"capital": "Buenos Aires", "população": 45100000},
    "Japão": {"capital": "Tóquio", "população": 125800000}
}

print("\nCapitais:")

for pais, info in paises.items():    
    for chave, valor in info.items():
        if chave == "capital":
            print("Capital de", pais, ":", valor)

''' Fim Exercicio 49 '''
''' ----------------- '''
''' Inicio Exercicio 50 '''

dicHobbies_ex50 = {
    "Gonçalo": ["leitura", "natação", "cinema"],
    "Francelino": ["futebol", "videogame", "cozinhar"],
    "Alvaro": ["leitura", "jardinagem", "pintura"],
    "Guedes": ["corrida", "musculação", "yoga"],
    "Wallace": ["leitura", "dança", "viagem"],
    "H Aquino": ["fotografia", "ciclismo", "leitura"]
}

print("\nPessoas que têm 'leitura' como hobby:")
for nome, hobbies in dicHobbies_ex50.items():
    if "leitura" in hobbies:
        print(f"- {nome}")

''' Fim Exercicio 50 '''
''' ----------------- '''
''' --------------- Fim Exercícios 41 ao 50 --------------- '''