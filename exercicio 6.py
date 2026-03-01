from datetime import datetime, timedelta

agora = datetime.now()
fabricacao = input("Digite a data de fabricação do produto: ")
fabricacao = datetime.strptime(fabricacao, "%Y,%m,%d")
validade = fabricacao + timedelta(days=180)

print(f"A data de validade do produto é {validade}")

if agora.date() <= validade.date():
    print("O Produto está válido :) ")
else: 
    print("O produto está vencido :(" )



