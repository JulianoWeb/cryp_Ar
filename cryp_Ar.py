from cryptography.fernet import Fernet
import os
from colorama import init, Fore, Style
import tkinter as tk
from tkinter import filedialog

# Inicializar colorama
init()

def gerar_chave():
    chave = Fernet.generate_key()
    return chave

def salvar_chave(chave):
    with open('chave.txt', 'w') as file:
        file.write(chave.decode())

def criptografar_arquivo(chave, arquivo):
    f = Fernet(chave)
    with open(arquivo, 'rb') as file:
        dados = file.read()
    dados_criptografados = f.encrypt(dados)
    with open(arquivo, 'wb') as file:
        file.write(dados_criptografados)

def descriptografar_arquivo(chave, arquivo):
    f = Fernet(chave)
    with open(arquivo, 'rb') as file:
        dados_criptografados = file.read()
    dados_descriptografados = f.decrypt(dados_criptografados)
    with open(arquivo, 'wb') as file:
        file.write(dados_descriptografados)

def selecionar_arquivo():
    root = tk.Tk()
    root.withdraw()
    arquivo = filedialog.askopenfilename()
    return arquivo

def main():
    print(Fore.CYAN + "Gerador de Chave de Criptografia" + Style.RESET_ALL)
    opcao = input(Fore.YELLOW + "Criptografar (C) ou Descriptografar (D)? " + Style.RESET_ALL)
    
    if opcao.upper() == 'C':
        chave = gerar_chave()
        print(Fore.GREEN + "Chave gerada:" + Style.RESET_ALL, chave)
        salvar_chave(chave)
        print(Fore.GREEN + "Chave salva em chave.txt" + Style.RESET_ALL)
        print(Fore.YELLOW + "Selecione o arquivo que deseja criptografar:" + Style.RESET_ALL)
        arquivo = selecionar_arquivo()
        print(Fore.GREEN + "Arquivo selecionado:" + Style.RESET_ALL, arquivo)
        criptografar_arquivo(chave, arquivo)
        print(Fore.GREEN + "Arquivo criptografado com sucesso!" + Style.RESET_ALL)
    elif opcao.upper() == 'D':
        print(Fore.YELLOW + "Selecione o arquivo que deseja descriptografar:" + Style.RESET_ALL)
        arquivo = selecionar_arquivo()
        print(Fore.GREEN + "Arquivo selecionado:" + Style.RESET_ALL, arquivo)
        chave = input(Fore.YELLOW + "Digite a chave de descriptografia: " + Style.RESET_ALL).encode()
        descriptografar_arquivo(chave, arquivo)
        print(Fore.GREEN + "Arquivo descriptografado com sucesso!" + Style.RESET_ALL)
    else:
        print(Fore.RED + "Opção inválida" + Style.RESET_ALL)

if __name__ == "__main__":
    main()


#wello word
