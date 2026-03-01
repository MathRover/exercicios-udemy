from datetime import datetime

agora = datetime.now()

hora = agora.hour

if hora < 12:
    print("bom Dia!!")

elif hora >= 12 and hora <18:
    print("boa tarde!!")

else:
    print("Boa noite!!")

