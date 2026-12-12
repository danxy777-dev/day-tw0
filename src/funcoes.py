# funções das tarefas N°01 a N°20

# Nº 01

import random
import string
import time

def modulo_nome(num):
    return f"Module_A1_{num:02d}"


# Nº 02
def pasta_projeto(num):
    return rf"D:\swt_project_ma1_{num:02d}"


# Nº 03
def nome_requisicao(n, nome):
    return f"{n:02d}_{nome}"


# Nº 04
def contar_vogais(texto):
    contador = 0
    for letra in texto.lower():
        if letra in "aeiou":
            contador += 1
    return contador


# Nº 05
def eh_palindromo(texto):
    limpo = texto.lower().replace(" ", "")
    return limpo == limpo[::-1]

# Nº 06
def classificar_status(codigo):
    if 200 <= codigo <= 299:
        return "Sucesso"
    elif 300 <= codigo <= 399:
        return "Redirecionamento"
    elif 400 <= codigo <= 499:
        return "Erro do cliente"
    elif 500 <= codigo <= 599:
        return "Erro do servidor"
    else:
        return "Inválido"


# Nº 07
def senha_valida(senha):
    if len(senha) < 8:
        return False
    tem_letra = False
    tem_numero = False
    for caractere in senha:
        if caractere.isalpha():
            tem_letra = True
        if caractere.isdigit():
            tem_numero = True
    return tem_letra and tem_numero


# Nº 08
def maior_de_tres(a, b, c):
    maior = a
    if b > maior:
        maior = b
    if c > maior:
        maior = c
    return maior


# Nº 09
def bissexto(ano):
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)


# Nº 10
def soma_pares(limite):
    total = 0
    for i in range(1, limite + 1):
        if i % 2 == 0:
            total += i
    return total

# Nº 11
def gerar_contas(n):
    contas = []
    for i in range(1, n + 1):
        contas.append(f"user{i}@test.global")
    return contas


# Nº 12
def resumo_testes(status):
    passou = 0
    falhou = 0
    for codigo in status:
        if codigo == 200:
            passou += 1
        else:
            falhou += 1
    return f"PASS: {passou} | FAIL: {falhou}"


# Nº 13
def fizzbuzz(n):
    resultado = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            resultado.append("FizzBuzz")
        elif i % 3 == 0:
            resultado.append("Fizz")
        elif i % 5 == 0:
            resultado.append("Buzz")
        else:
            resultado.append(str(i))
    return resultado


# Nº 14
def tabuada(n):
    linhas = []
    for i in range(1, 11):
        linhas.append(f"{n} x {i} = {n * i}")
    return linhas


# Nº 15
def soma_lista(numeros):
    total = 0
    for num in numeros:
        total += num
    return total


# Nº 16
def eh_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# Nº 17
def nota_j(a1, a2, a3, maximo):
    media = (a1 + a2 + a3) / 3
    nota = (media / 3) * maximo
    return round(nota, 2)


# Nº 18
def gerar_texto(tamanho=6):
    caracteres = string.ascii_lowercase + string.digits
    return "".join(random.choices(caracteres, k=tamanho))


# Nº 19
def gerar_email():
    timestamp = int(time.time())
    return f"auto_{timestamp}@test.com"


# Nº 20
def gerar_code_verifier(tamanho=64):
    if tamanho < 43 or tamanho > 128:
        raise ValueError("O tamanho deve estar entre 43 e 128.")
    caracteres = string.ascii_letters + string.digits + "-._~"
    return "".join(random.choices(caracteres, k=tamanho))