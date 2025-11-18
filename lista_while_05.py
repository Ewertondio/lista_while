
n = 1
while n <= 10:
    n += 1
    print(n)



n = 10
while n >= 1:
    n -= 1
    print(n)

n = 0
while n <= 20:
    n += 2
    print(n)

n = 1
while n <= 19:
    n += 2
    print(n)

fim = int(input("escreva um número: "))
n = 1
while n <= fim:
    n += 1
    print(n)

palavra = input("escreva uma palavra: ")
n = 1
while n <= 5:
    n += 1
    print(palavra)

n = 1
while n <= 10:
    n += 1
    print(2, "x", n, "=", 2*n)

num = int(input("numero: "))
n = 1
while n <= 10:
    n += 1
    print(num, "x", n, "=", num*n)

n = 1
while n <= 5:
    nome = input("escreva uma palavra: ")
    n += 1
    print(nome)

n = 1
soma = 0
while n <= 5:
    num = int(input("escreva um numero: "))
    soma += num
    n += 1

print("Soma =", soma)

n = 0
while n <= 50:
    print(n)
    n += 5

fim = int(input("escreva um numero: "))
n = 0
while n <= fim:
    print(n)
    n += 1

num = int(input("escreva um numero (0 parar): "))
while num != 0:
    num = int(input("escreva um numero (0 parar): "))

senha = input("senhas: ")
while senha != "1234":
    senha = input("senhas: ")
print("entrou!")

n = 1
while n <= 100:
    if n % 10 == 0:
        print(n)
    n += 1

n = 1
while n <= 20:
    print(n)
    n += 1

palavra = input("write a word: ")
i = 0
while i < len(palavra):
    print(palavra[i])
    i += 1

fim = int(input("write a number: "))
n = 1
soma = 0
while n <= fim:
    soma += n
    n += 1
print("Soma =", soma)

num = int(input("write a number (negative to stop): "))
while num >= 0:
    num = int(input("write a number (negative to stop): "))

palavra = input("Digite uma palavra: ")
i = 0
cont = 0
while i < len(palavra):
    cont += 1
    i += 1
print("Quantidade de letras:", cont)

n = 50
while n <= 100:
    print(n)
    n += 1

n = 0
while n <= 30:
    print(n)
    n += 2

n = 1
while n <= 10:
    num = int(input("numero: "))
    if num % 2 == 0:
        print("Par:", num)
    n += 1

n = 1
cont = 0
while cont < 15:
    print(n * 3)
    cont += 1
    n += 1

nota = float(input("não (-1 para parar): "))
cont = 0

while nota != -1:
    cont += 1
    nota = float(input("não (-1 para parar): "))

print("Quantidade de notas digitadas:", cont)

num = int(input("escreva um número: "))
res = 1
n = num
while n > 0:
    res *= n
    n -= 1
print("Fatorial =", res)
frase = input("escreva uma frase: ")
i = 0
vogais = 0
while i < len(frase):
    if frase[i].lower() in "aeiou":
        vogais += 1
    i += 1
print("Vogais:", vogais)

soma = 0
while soma <= 50:
    num = int(input("numero: "))
    soma += num
print("Soma final:", soma)

n = 1
soma = 0
while n <= 5:
    idade = int(input("escreva uma idade: "))
    soma += idade
    n += 1
print("Média =", soma / 5)

lista = []
num = input("escreva um número ou 'fim': ")

while num != "fim":
    lista.append(num)
    num = input("escreva um número ou 'fim': ")

print(lista)