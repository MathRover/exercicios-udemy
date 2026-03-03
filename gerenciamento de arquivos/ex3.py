from pathlib import Path

entrada = Path("dados/entrada")

for arquivo in entrada.glob("*.txt"):
    print(arquivo.name)
