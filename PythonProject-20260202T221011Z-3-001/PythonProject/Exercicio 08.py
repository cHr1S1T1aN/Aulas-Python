"""crie um programa que leia o nome completo de uma pessoa e mostre:
1.O nome com todas as letras maiúsculas
2.O nome com todas minúsculas
3.Quantas letras ao todo (sem considerar os espaços)
4.Quantas letras tem o primeiro nome
"""
#Strings
#Fatiamentos
"""
nome = 'Luis Eulálio'
print(nome[3])
print(nome[2:5])
print(nome[:5])
print(nome[-1])
print(nome[7:])

#Analise
print(len(nome))
print(nome.count('l')
print(nome.find('i'))
print(nome.rfind('i'))

#transformacao

print(nome.upper())
print(nome.lower())
print(nome.replace('i','o'))

#remover espaços antes e depois

nome = input('digite seu nome: ').strip()
print(nome)

"""
nome = str(input(f'nome completo: ')).strip()
print(f'nome em caixa alta: {nome.upper()}')
print(f'nome em caixa baixa: {nome.lower()}')
print(f'quantidade de letras sem contar os espaços vazios: {len(nome) - nome.count(' ')}')
print(f'quantidade de letras no nome: {nome.find(' ')}')
quantidadenum = len(nome)
print(f'quantidade de letras contando os espaços vazios: {quantidadenum}')



