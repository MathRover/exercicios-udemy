with open ("acesso.log","r") as arquivo:
    palavra_passe = input("Digite uma palavra chave para o arquivo (ex: ERROR, INFO, WARNING): ")
    for linha in arquivo.readlines():
        if palavra_passe.upper() in linha: 
            print(linha)