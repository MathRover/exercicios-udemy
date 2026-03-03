from datetime import datetime

def assinatura(nome):
    agora = datetime.now()

    data_formatada = agora.strftime("%d de %B de %Y às %H:%M")

    print(f"Assinatura gerada por {nome} em {data_formatada}")


nome = input("Digite seu nome: ")
assinatura(nome)  