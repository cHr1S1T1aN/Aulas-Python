
"""
Crie um programa que leia um nome, e mostre o primeiro e o último nome
"""
nome = str(input(f'nome completo: ')).strip()
print(f'o primeiro nome é: {nome[0 : nome.find(' ')]}')
print(f'o ultimo nome é: {nome[nome.rfind(' ') +1 : ]}')