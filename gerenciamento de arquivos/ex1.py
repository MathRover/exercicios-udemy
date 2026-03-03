# Exercício 1 – Criando estrutura de pastas

# Crie a seguinte estrutura:

#     ├──dados/
#     │  ├── entrada/
#     │  └── saida/
#     ├──relatorios/

#     Crie todas as pastas em uma única execução do seu código.

from pathlib import Path

nova_pasta = Path("Dados/Entrada/Saida")
nova_pasta.mkdir(exist_ok=True, parents=True)

relatorios = Path("relatorios")
relatorios.mkdir(exist_ok=True, parents=True)