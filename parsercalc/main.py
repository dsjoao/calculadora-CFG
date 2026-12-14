import grammar

print('Calculadora (digite sair para fechar)')

while True:
    entrada = input('> ')
    if entrada == 'sair':
        break
    if entrada.strip() == '':
        continue
    r = grammar.calcular(entrada)
    if grammar.erro:
        print('erro:', grammar.erro)
    else:
        if r == int(r):
            r = int(r)
        print(r)
