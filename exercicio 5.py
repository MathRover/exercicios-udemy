from datetime import datetime, timedelta

agora = datetime.now()
evento = input("Digite a data do evento: (ex: y/m/d) ")
evento = datetime.strptime(evento, "%Y/%m/%d")
dias_faltando = evento - agora

if agora > evento:
    print("O evento já aconteceu, sinto muito")

elif agora == agora:
    print("O evento vai acontecer hoje!!")

print(f"faltam {dias_faltando} para o evento acontecer :) ")