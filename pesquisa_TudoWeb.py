print('Pesquisa de opinião  sobre o atendimento ao público da emprensa TudoWeb')
print('-'*170)
excelente = 0
ruim = 0
bom = 0

for pesquisa_opinião in range(50):
    nome= input('Digite seu nome: ')
    idade= input('Digite sua idade: ')
    opiniao= input('Qual a sua opinião?: '
    '1-[Excelente] '
    '2-[Bom] '
    '3-[Ruim] ')
    print('-'*170)

    if opiniao == '1':
        excelente +=1
    
    elif opiniao == '2':
        bom +=1

    elif opiniao == '3':
        ruim +=1

print('-'*170)
print('Resultado')
print('Quantidade de excelentes:', excelente)
print('Quantidade de bons:', bom)
print('Quantidade de ruim:', ruim)