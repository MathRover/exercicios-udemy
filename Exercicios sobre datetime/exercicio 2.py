from datetime import datetime

agora = datetime.now()
meses = agora.month
fim = datetime(2026, 12, 31)
contagem = fim - datetime.now()

print(agora.strftime(f"Hoje é mês: %m faltam {contagem} para o ano acabar"))

