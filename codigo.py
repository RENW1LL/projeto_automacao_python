# bibliotecas = pacotes de código
# pip install pyautogui
# pip install pandas openpyxl 

import pyautogui
import time
import pandas

# pyautogui.click -> clica
# pyautogui.write -> escreve um texto

# pyautogui.press -> aperta uma tecla
# pyautogui.hotkey -> aperta um atalho
pyautogui.PAUSE = 0.5 #Diminui a velocidade do programa a cada comando para nao travar
link ="https://dlp.hashtagtreinamentos.com/python/intensivao/login"
# Passo a passo do seu programa
# Passo 1: Entrar no sistema da empresa
# abriria o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(3)
pyautogui.click(x=519, y=440)
time.sleep(4)
pyautogui.write(link)
pyautogui.press("enter")
# fazer uma pausa maior pro site carregar
time.sleep(3)

# Passo 2: Fazer login
# clicar no campo de email
pyautogui.click(x=519, y=354)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab") # passar para o proximo campo
pyautogui.write("Sua senha") 
pyautogui.press("tab") # passar para o botao
pyautogui.press("enter")
# fazer uma pausa maior pro site carregar
time.sleep(4)

# Passo 3: Abrir base de dados (Importar o arquivo)
tabela = pandas.read_csv("produtos.csv") # Recebe o arquivo, le os dados e armazena na variavel

for linha in tabela.index:
    # Passo 4: Cadastrar 1 produto
    #codigo
    pyautogui.click(x=409, y=261) # clicar no campo do codigo
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo) # Digitar o codigo
    pyautogui.press("tab") #passar para o proximo campo

    # marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)  
    pyautogui.press("tab")

    # tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo) 
    pyautogui.press("tab")

    # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria) 
    pyautogui.press("tab")

    # preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    # custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo) 
    pyautogui.press("tab")

    # obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs) 
    pyautogui.press("tab") #passar para o botao enviar
    pyautogui.press("enter") # clicou no enviar
    pyautogui.scroll(5000) 
# Passo 5: Repetir o passo 5 até acabar a lista de produtos

# voltar para o inicio da tela 
# positivo = scroll pra cima, negativo = scroll pra baixo

# for linha in tabela.index: (index = linhas, columns = colunas)

#Passar as informações formatadas como texto (str())
