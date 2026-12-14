tokens = []
pos = 0
erro = None


def tokenizar(texto):
    global erro
    lista = []
    i = 0
    while i < len(texto):
        c = texto[i]
        if c == ' ':
            i += 1
        elif c.isdigit() or c == '.':
            num = ''
            while i < len(texto) and (texto[i].isdigit() or texto[i] == '.'):
                num += texto[i]
                i += 1
            if num.count('.') > 1 or num == '.':
                erro = 'numero invalido: ' + num
                return None
            lista.append(num)
        elif c in '+-*/()':
            lista.append(c)
            i += 1
        else:
            erro = 'caractere invalido: ' + c
            return None
    return lista


def atual():
    if pos < len(tokens):
        return tokens[pos]
    return None


def consumir():
    global pos
    t = tokens[pos]
    pos += 1
    return t


def expr():
    valor = termo()
    if erro:
        return None
    while atual() == '+' or atual() == '-':
        op = consumir()
        direita = termo()
        if erro:
            return None
        if op == '+':
            valor = valor + direita
        else:
            valor = valor - direita
    return valor


def termo():
    global erro
    valor = fator()
    if erro:
        return None
    while atual() == '*' or atual() == '/':
        op = consumir()
        direita = fator()
        if erro:
            return None
        if op == '*':
            valor = valor * direita
        else:
            if direita == 0:
                erro = 'divisao por zero'
                return None
            valor = valor / direita
    return valor


def fator():
    global erro
    t = atual()
    if t is None:
        erro = 'expressao incompleta'
        return None
    if t == '-':
        consumir()
        valor = fator()
        if erro:
            return None
        return -valor
    if t == '(':
        consumir()
        valor = expr()
        if erro:
            return None
        if atual() != ')':
            erro = 'faltou fechar parenteses'
            return None
        consumir()
        return valor
    if t[0].isdigit() or t[0] == '.':
        consumir()
        return float(t)
    erro = 'token inesperado: ' + t
    return None


def calcular(texto):
    global tokens, pos, erro
    erro = None
    pos = 0
    tokens = tokenizar(texto)
    if erro:
        return None
    resultado = expr()
    if erro:
        return None
    if pos != len(tokens):
        erro = 'token inesperado: ' + tokens[pos]
        return None
    return resultado
