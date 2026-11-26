import re

def infijo_a_postfijo(expresion):

    precedencia = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    asociatividad_derecha = {'^'}
    pila = []
    salida = []
    tokens = re.findall(r'[A-Za-z_][A-Za-z0-9_]*|\d+(?:\.\d+)?|[()+\-*/^]', expresion)

    for token in tokens:

        # Caso 1: El token es un operando (Letra o Número)
        if token not in precedencia and token not in ('(', ')'):
            salida.append(token)

        # Caso 2: Paréntesis de apertura
        elif token == '(':
            pila.append(token)

        # Caso 3: Paréntesis de cierre
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())

            if pila:
                pila.pop()

        # Caso 4: El token es un operador
        elif token in precedencia:
            
            while (pila and pila[-1] != '(' and (precedencia[pila[-1]] > precedencia[token] or (precedencia[pila[-1]] == precedencia[token] and token not in asociatividad_derecha))):
                salida.append(pila.pop())

            pila.append(token)

    # Vaciar la pila
    while pila:
        salida.append(pila.pop())

    return salida


def generar_cuartetos(postfijo):

    pila = []
    cuartetos = []
    contador = 1

    operadores = {'+', '-', '*', '/', '^'}

    for token in postfijo:

        # Si es un operando, se almacena en la pila
        if token not in operadores:
            pila.append(token)

        # Si es un operador, se generan los cuartetos
        else:

            operando2 = pila.pop()
            operando1 = pila.pop()

            resultado = "R" + str(contador)

            cuarteto = (token, operando1, operando2, resultado)

            cuartetos.append(cuarteto)

            # Guardar el resultado temporal
            pila.append(resultado)

            contador += 1

    return cuartetos, pila[-1]


# Programa principal
if __name__ == "__main__":

    ejemplo = "A + B * C ^ D - E"

    # Conversion a notacion postfija
    postfijo = infijo_a_postfijo(ejemplo)

    # Generacion de cuartetos
    cuartetos, resultado = generar_cuartetos(postfijo)

    print("Expresion infija:", ejemplo)

    print("Expresion postfija:", " ".join(postfijo))

    print("\nCUARTETOS")
    print("Operador | Operando 1 | Operando 2 | Resultado")

    for c in cuartetos:
        print(c[0], "|", c[1], "|", c[2], "|", c[3])

    print("\nResultado final:", resultado)