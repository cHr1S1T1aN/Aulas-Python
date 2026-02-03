"""
Crie um programa que leia uma frase e mostre:
Quantas vezes aparece a letra “a”
Em que posição ela aparece a primeira vez
Em que posição ela aparece na última vez
"""
nome = str(input(f'nome completo: ')).strip()
print(f'nome do meio: {nome[nome.find(' ') +1 : nome.rfind(' ')]}'
    f'\nquantidade das letras a: {nome.count('a')}'
    f'\nposição do primeiro a:  {nome.find('a')}'
    f'\nultima vez que aparece a letra a: {nome.rfind('a')}')