#importar o necessario para a automação;
import pyautogui
import time 

#Entrar no navegador de preferencia e acessar o site;

pyautogui.PAUSE = 2 #Se for preciso aumentar o tempo por conta da velocidade do computador;
pyautogui.press('win')
pyautogui.write('chrome') #se for outros navegadores que precisam de login , terá que configurar para se adequar;
pyautogui.press('enter')

#digitar a site;

link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login' #se o link da empresa for diferente , configure;
pyautogui.write(link)

#Entrar no Site;
#E fazer login;

pyautogui.press('enter')
time.sleep(3) 
pyautogui.click(x=729 , y=411) # Pode variar dependendo da resolução do computador;
#Usuario;
pyautogui.write('usuariox') 
pyautogui.press('tab')
#Senha;
pyautogui.write('senhax')
pyautogui.press('enter')

#importar a base dos produtos para cadastrar;

import pandas as pd #responsável por analisar os dados da tabela csv;

tabela = pd.read_csv('produtos.csv')

print(tabela)

sucessos = 0
erros = 0

#cadastrar os produtos;

for linha in tabela.index: #repetição de cadastramento;
    try:
        #clicar no campo de codigo
        pyautogui.click(x=726 , y=281) # Pode variar dependendo da resolução do computador;
     
     #pegar da tabela o valor do campo que a gante quer preencher;
     
        codigo = tabela.loc[linha , 'codigo']
     #preencher o campo;
     
        pyautogui.write(str(codigo))
    #passar para o proximo campo;

        pyautogui.press('tab')
    #preencher campo;
     
    #todos os topicos podera ser substituido dependendo da lista de produtos;
    #marca;
        pyautogui.write(str(tabela.loc [linha ,'marca'])) 
        pyautogui.press('tab')
    #tipo ;
        pyautogui.write(str(tabela.loc [linha , 'tipo'])) 
        pyautogui.press('tab')
    #categoria;
        pyautogui.write(str(tabela.loc [linha , 'categoria']))
        pyautogui.press('tab')
    #preco_unitario;
        pyautogui.write(str(tabela.loc [linha , 'preco_unitario']))
        pyautogui.press('tab')
    #custo;
        pyautogui.write(str(tabela.loc [linha , 'custo' ]))
        pyautogui.press('tab')
    #observação;
        obs = tabela.loc[linha , 'obs']
        
        if not pd.isna(obs):
            pyautogui.write(str(tabela.loc [linha , 'obs']))
        pyautogui.press('tab')
        pyautogui.press('enter')
        sucessos += 1
    except:
        erros += 1
            
     #Aqui onde vai mostrar os erros , sucessos e totais;
total = len(tabela)

print("\n========== RESULTADO ==========")
print(f"Total de produtos: {total}") #Total;
print(f"Produtos cadastrados: {sucessos}") #Sucessos;
print(f"Erros: {erros}") #Erros;
print("================================")    #se precisar de scroll , usar o comando , *pyautogui.scroll(xxxx)*;
