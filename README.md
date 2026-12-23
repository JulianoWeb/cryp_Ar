# Criptografador de Arquivos 🔐

Programa simples feito em Python para criptografar e descriptografar arquivos usando uma chave de segurança.

## Funcionalidades

* Geração automática de chave
* Criptografia de arquivos
* Descriptografia de arquivos
* Seleção de arquivo por janela
* Salvamento da chave em `chave.txt`
* Interface no terminal com cores

## Como instalar

Instale as dependências:

```bash
pip install cryptography colorama
```

## Como usar

Execute:

```bash
python main.py
```

Escolha:

```text
C = Criptografar
D = Descriptografar
```

Ao criptografar, uma chave será gerada e salva em:

```text
chave.txt
```

**Guarde essa chave com segurança.** Sem ela, o arquivo criptografado não poderá ser descriptografado.

## Tecnologias

* Python
* Cryptography
* Fernet
* Colorama
* Tkinter




