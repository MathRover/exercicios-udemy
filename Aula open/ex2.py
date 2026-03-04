# Exercício 2 — Contador de letras

# Crie um arquivo chamado mensagem.txt com um parágrafo de texto que você inventar. Depois, escreva um script que conte e exiba quantas letras existem nesse texto.

with open ("mensagem.txt", "a", encoding= "utf-8") as arquivo:
    arquivo.write("ALGUM PARAGRÁFO AI QUE EU INVEITEI AGORA MEU 10")

with open ("mensagem.txt", "r", encoding= "utf-8") as arquivo:
    texto = arquivo.read()
    contador = 0
    for letra in texto:
        if letra.isalpha():
            contador += 1
print(contador)