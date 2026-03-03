from datetime import datetime, timedelta

agora = datetime.now()
futuro = datetime(2026, 12,31)

fim_ano = futuro - agora

print(f"Para o fim do ano faltam: {fim_ano}")