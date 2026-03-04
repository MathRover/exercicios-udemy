# Exercício 1 — Criando um relatório simples

#     Crie um arquivo chamado relatorio.txt que contenha a frase "Estou aprendendo Python!

#     Inclua no final do arquivo a data e hora de criação do arquivo de forma automática


from datetime import datetime

agora = datetime.now()


with open ("relatorio.txt", "a") as arquivo:
    arquivo.write("Estou aprendendo Pythoon!!\n")
    arquivo.write(agora.strftime("O arquivo foi gerado no dia %d/%m e na hora %H:%M"))
