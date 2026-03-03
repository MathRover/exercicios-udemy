# Exercício 2 – Criar vários arquivos de exemplo

# Dentro da pasta entrada/, crie 3 arquivos vazios:

#     dados1.txt

#     dados2.txt

#     dados3.txt

from pathlib import Path

pasta = Path("dados/entrada")

(pasta / "dados1.txt").touch()
(pasta / "dados2.txt").touch()
(pasta / "dados3.txt").touch()

print("Arquivos criados com sucesso!")