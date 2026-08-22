#importar o necessario para a automação;
# ==========================================
#        IMPORTAR O NECESSÁRIO
# ==========================================

import pyautogui
import time
import pandas as pd


# ==========================================
#        ENTRAR NO NAVEGADOR
# ==========================================

pyautogui.PAUSE = 2  # Se for preciso aumentar o tempo por conta da velocidade do computador

pyautogui.press('win')
pyautogui.write('chrome')  # Se for outro navegador, configure conforme necessário
pyautogui.press('enter')


# ==========================================
#              ACESSAR O SITE
# ==========================================

link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'

pyautogui.write(link)
pyautogui.press('enter')

time.sleep(3)


# ==========================================
#                LOGIN
# ==========================================

pyautogui.click(x=729, y=411)  # Pode variar dependendo da resolução do computador

# Usuário
pyautogui.write('usuariox')

pyautogui.press('tab')

# Senha
pyautogui.write('senhax')

pyautogui.press('enter')


# ==========================================
#        IMPORTAR A BASE DOS PRODUTOS
# ==========================================

tabela = pd.read_csv('produtos.csv')  # Lê os dados da planilha CSV


# ==========================================
#          VALIDAÇÃO DA PLANILHA
# ==========================================

colunas_obrigatorias = [  # Define quais colunas precisam existir
    'codigo',             # Código do produto
    'marca',              # Marca do produto
    'tipo',               # Tipo do produto
    'categoria',          # Categoria do produto
    'preco_unitario',     # Preço de venda
    'custo'               # Custo do produto
]


colunas_faltando = [  # Cria uma lista com as colunas que estiverem faltando
    coluna for coluna in colunas_obrigatorias
    if coluna not in tabela.columns
]


# ==========================================
#              CABEÇALHO
# ==========================================

print("\n" + "=" * 50)
print("              CADASTRA.AI")
print("=" * 50)


# ==========================================
#       VERIFICAR COLUNAS OBRIGATÓRIAS
# ==========================================

if colunas_faltando:

    print("❌ ERRO NA PLANILHA")
    print("\nColunas obrigatórias não encontradas:")

    for coluna in colunas_faltando:
        print(f"   • {coluna}")

    print("\nCorrija a planilha e tente novamente.")
    print("=" * 50)


else:

    print("✅ ESTRUTURA DA PLANILHA OK")


    # ==========================================
    #       VERIFICAR CAMPOS VAZIOS
    # ==========================================

    colunas_para_validar = [
        'codigo',
        'marca',
        'tipo',
        'categoria',
        'preco_unitario',
        'custo'
    ]


    dados_vazios = tabela[colunas_para_validar].isnull().sum()


    if dados_vazios.sum() > 0:

        print("❌ EXISTEM CAMPOS VAZIOS")
        print("\nCampos que precisam ser preenchidos:")

        for coluna, quantidade in dados_vazios.items():

            if quantidade > 0:
                print(f"   • {coluna}: {quantidade} vazio(s)")

        print("\nCorrija a planilha e tente novamente.")
        print("=" * 50)


    else:

        print("✅ CAMPOS OBRIGATÓRIOS PREENCHIDOS")
        print(f"📊 Registros encontrados: {len(tabela)}")
        print("🚀 Dados prontos para processamento.")
        print("=" * 50)


                # ==========================================
        #       CONTADORES DA AUTOMAÇÃO
        # ==========================================

        sucessos = []
        erros = []

        # ==========================================
        #          VALIDAR PREÇO E CUSTO
        # ==========================================

        precos_invalidos = pd.to_numeric(
            tabela['preco_unitario'],
            errors='coerce'
        ).isna()

        custos_invalidos = pd.to_numeric(
            tabela['custo'],
            errors='coerce'
        ).isna()

        if precos_invalidos.any() or custos_invalidos.any():

            print("❌ VALORES NUMÉRICOS INVÁLIDOS")

            if precos_invalidos.any():
                print("\nPreços inválidos:")

                for linha in tabela.index[precos_invalidos]:
                    print(
                        f"   • Linha {linha + 2}: "
                        f"{tabela.loc[linha, 'preco_unitario']}"
                    )

            if custos_invalidos.any():
                print("\nCustos inválidos:")

                for linha in tabela.index[custos_invalidos]:
                    print(
                        f"   • Linha {linha + 2}: "
                        f"{tabela.loc[linha, 'custo']}"
                    )

            print("\nCorrija os valores e tente novamente.")
            print("=" * 50)

        else:

            print("✅ PREÇOS E CUSTOS VÁLIDOS")

            # ==========================================
            #       VALIDAR CÓDIGOS DUPLICADOS
            # ==========================================

            codigos_duplicados = tabela[
                tabela['codigo'].duplicated(keep=False)
            ]

            if not codigos_duplicados.empty:

                print("❌ CÓDIGOS DUPLICADOS ENCONTRADOS")
                print("\nCódigos repetidos:")

                codigos_repetidos = codigos_duplicados['codigo'].unique()

                for codigo in codigos_repetidos:

                    quantidade = (
                        tabela['codigo'] == codigo
                    ).sum()

                    print(
                        f"   • {codigo} → "
                        f"{quantidade} ocorrências"
                    )

                print(
                    "\nCorrija os códigos duplicados "
                    "e tente novamente."
                )

                print("=" * 50)

            else:

                print("✅ NENHUM CÓDIGO DUPLICADO")
                print(f"📊 Registros encontrados: {len(tabela)}")
                print("🚀 Planilha pronta para processamento.")
                print("=" * 50)

                # ==========================================
                #          CADASTRAR OS PRODUTOS
                # ==========================================

                for linha in tabela.index:

                    codigo = tabela.loc[linha, 'codigo']

                    try:

                        # Código
                        pyautogui.click(x=726, y=281)
                        pyautogui.write(str(codigo))
                        pyautogui.press('tab')

                        # Marca
                        pyautogui.write(
                            str(tabela.loc[linha, 'marca'])
                        )
                        pyautogui.press('tab')

                        # Tipo
                        pyautogui.write(
                            str(tabela.loc[linha, 'tipo'])
                        )
                        pyautogui.press('tab')

                        # Categoria
                        pyautogui.write(
                            str(tabela.loc[linha, 'categoria'])
                        )
                        pyautogui.press('tab')

                        # Preço unitário
                        pyautogui.write(
                            str(tabela.loc[linha, 'preco_unitario'])
                        )
                        pyautogui.press('tab')

                        # Custo
                        pyautogui.write(
                            str(tabela.loc[linha, 'custo'])
                        )
                        pyautogui.press('tab')

                        # Observação
                        obs = tabela.loc[linha, 'obs']

                        if not pd.isna(obs):
                            pyautogui.write(str(obs))

                        pyautogui.press('tab')
                        pyautogui.press('enter')
                        time.sleep(2)  
                        
                        # Registrar sucesso
                        sucessos.append(codigo)

                    except Exception as erro:

                        # Registrar erro
                        erros.append(codigo)
                        print(f"❌ Erro no produto {codigo}: {erro}")

                # ==========================================
                #             RELATÓRIO FINAL
                # ==========================================

                total = len(tabela)

                quantidade_sucessos = len(sucessos)
                quantidade_erros = len(erros)

                if total > 0:

                    taxa_sucesso = (
                        quantidade_sucessos / total
                    ) * 100

                    taxa_erro = (
                        quantidade_erros / total
                    ) * 100

                else:

                    taxa_sucesso = 0
                    taxa_erro = 0

                print("\n" + "=" * 50)
                print("              RELATÓRIO FINAL")
                print("=" * 50)

                print(
                    f"📦 Total de produtos:        {total}"
                )

                print(
                    f"✅ Cadastros realizados:     "
                    f"{quantidade_sucessos}"
                )

                print(
                    f"❌ Cadastros com erro:       "
                    f"{quantidade_erros}"
                )

                print(
                    f"📈 Taxa de sucesso:          "
                    f"{taxa_sucesso:.1f}%"
                )

                print(
                    f"📉 Taxa de erro:             "
                    f"{taxa_erro:.1f}%"
                )

                # ==========================================
                #          PRODUTOS CADASTRADOS
                # ==========================================

                if sucessos:

                    print("\n✅ PRODUTOS CADASTRADOS:")

                    for codigo in sucessos:
                        print(f"   • {codigo}")

                # ==========================================
                #            PRODUTOS COM ERRO
                # ==========================================

                if erros:

                    print("\n❌ PRODUTOS COM ERRO:")

                    for codigo in erros:
                        print(f"   • {codigo}")

                print("=" * 50)
                print("          ✅ EXECUÇÃO FINALIZADA")
                print("=" * 50)