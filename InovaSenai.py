```python
# ==========================================
#        IMPORTAR O NECESSÁRIO
# ==========================================

# PyAutoGUI permite controlar mouse e teclado
# para realizar a automação no navegador.
import pyautogui

# Time permite criar pausas durante a execução,
# dando tempo para o navegador carregar.
import time

# Pandas permite ler, organizar e validar
# os dados presentes na planilha CSV.
import pandas as pd


# ==========================================
#        CONFIGURAÇÕES DA AUTOMAÇÃO
# ==========================================

# Define uma pausa padrão entre as ações
# realizadas pelo PyAutoGUI.
pyautogui.PAUSE = 2


# Define quantos produtos serão processados
# durante o teste.
#
# Para testar apenas 5 produtos:
LIMITE_PRODUTOS = 5
#
# Quando quiser processar todos os produtos,
# altere para:
# LIMITE_PRODUTOS = None


# ==========================================
#        ENTRAR NO NAVEGADOR
# ==========================================

# Abre o menu Iniciar do Windows.
pyautogui.press('win')

# Digita o nome do navegador.
# Se utilizar outro navegador, altere este nome.
pyautogui.write('chrome')

# Pressiona Enter para abrir o navegador.
pyautogui.press('enter')

# Aguarda o navegador abrir.
time.sleep(3)


# ==========================================
#             ACESSAR O SITE
# ==========================================

# Clica na barra de endereço do navegador.
#
# IMPORTANTE:
# Os parâmetros são SEMPRE x e y em minúsculo.
pyautogui.click(x=279, y=62)

# Armazena o endereço do sistema onde
# os produtos serão cadastrados.
link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'

# Digita o endereço no navegador.
pyautogui.write(link)

# Acessa o endereço informado.
pyautogui.press('enter')

# Aguarda o site carregar antes de continuar.
time.sleep(4)


# ==========================================
#                LOGIN
# ==========================================

# Clica no campo de login.
#
# As coordenadas podem mudar dependendo
# da resolução e posição da janela.
pyautogui.click(x=734, y=375)

# Digita o usuário.
pyautogui.write('usuariox')

# Passa para o próximo campo.
pyautogui.press('tab')

# Digita a senha.
pyautogui.write('senhax')

# Confirma o login.
pyautogui.doubleClick(958, 544, interval=0.2)

# Aguarda o sistema concluir o login.
time.sleep(4)


# ==========================================
#        IMPORTAR A BASE DOS PRODUTOS
# ==========================================

# Lê o arquivo produtos.csv utilizando Pandas
# e armazena os dados na variável tabela.
tabela = pd.read_csv('produtos.csv')


# ==========================================
#          VALIDAÇÃO DA PLANILHA
# ==========================================

# Define as colunas que obrigatoriamente
# precisam existir na planilha.
colunas_obrigatorias = [
    'codigo',          # Código do produto
    'marca',           # Marca do produto
    'tipo',            # Tipo do produto
    'categoria',       # Categoria do produto
    'preco_unitario',  # Preço de venda
    'custo'            # Custo do produto
]

# Verifica quais colunas obrigatórias
# não estão presentes na planilha.
colunas_faltando = [
    coluna
    for coluna in colunas_obrigatorias
    if coluna not in tabela.columns
]


# ==========================================
#              CABEÇALHO
# ==========================================

# Cria uma separação visual no terminal.
print("\n" + "=" * 50)

# Exibe o nome do sistema.
print("              CADASTRA.AI")

# Cria outra separação visual.
print("=" * 50)


# ==========================================
#       VERIFICAR COLUNAS OBRIGATÓRIAS
# ==========================================

# Verifica se existe alguma coluna obrigatória
# ausente na planilha.
if colunas_faltando:

    # Informa que existe um problema na estrutura.
    print("❌ ERRO NA PLANILHA")

    # Mostra quais colunas estão faltando.
    print("\nColunas obrigatórias não encontradas:")

    # Percorre todas as colunas ausentes.
    for coluna in colunas_faltando:
        print(f"   • {coluna}")

    # Orienta o usuário a corrigir a planilha.
    print("\nCorrija a planilha e tente novamente.")

    # Finaliza visualmente essa etapa.
    print("=" * 50)


else:

    # Informa que a estrutura da planilha está correta.
    print("✅ ESTRUTURA DA PLANILHA OK")


    # ==========================================
    #        VERIFICAR CAMPOS VAZIOS
    # ==========================================

    # Define quais colunas serão verificadas
    # para identificar campos sem informação.
    colunas_para_validar = [
        'codigo',
        'marca',
        'tipo',
        'categoria',
        'preco_unitario',
        'custo'
    ]

    # Cria uma cópia das colunas obrigatórias
    # para realizar as validações.
    dados_validacao = tabela[colunas_para_validar].copy()

    # Verifica valores nulos ou vazios.
    dados_vazios = {}

    # Percorre todas as colunas obrigatórias.
    for coluna in colunas_para_validar:

        # Converte os valores para texto temporariamente
        # para identificar campos vazios ou apenas com espaços.
        coluna_texto = dados_validacao[coluna].astype(str).str.strip()

        # Conta valores nulos ou campos vazios.
        quantidade_vazios = (
            dados_validacao[coluna].isna().sum()
            + (coluna_texto == '').sum()
            + (coluna_texto == 'nan').sum()
        )

        # Guarda a quantidade encontrada.
        dados_vazios[coluna] = quantidade_vazios


    # Verifica se existe pelo menos um
    # campo obrigatório vazio.
    if sum(dados_vazios.values()) > 0:

        # Informa que existem campos vazios.
        print("❌ EXISTEM CAMPOS VAZIOS")

        # Mostra os campos que precisam ser preenchidos.
        print("\nCampos que precisam ser preenchidos:")

        # Percorre cada coluna e sua quantidade
        # de valores vazios.
        for coluna, quantidade in dados_vazios.items():

            # Mostra somente as colunas que possuem
            # pelo menos um campo vazio.
            if quantidade > 0:
                print(
                    f"   • {coluna}: {quantidade} vazio(s)"
                )

        # Orienta a correção da planilha.
        print("\nCorrija a planilha e tente novamente.")

        print("=" * 50)


    else:

        # Informa que todos os campos obrigatórios
        # estão preenchidos.
        print("✅ CAMPOS OBRIGATÓRIOS PREENCHIDOS")

        # Mostra a quantidade total de registros
        # encontrados na planilha.
        print(f"📊 Registros encontrados: {len(tabela)}")

        # Informa que os dados podem continuar
        # para as próximas validações.
        print("🚀 Dados prontos para processamento.")

        print("=" * 50)


        # ==========================================
        #          CONTADORES DA AUTOMAÇÃO
        # ==========================================

        # Lista que armazenará os códigos
        # dos produtos cadastrados com sucesso.
        sucessos = []

        # Lista que armazenará os códigos
        # dos produtos que apresentarem erro.
        erros = []


        # ==========================================
        #          VALIDAR PREÇO E CUSTO
        # ==========================================

        # Tenta converter os valores de preço
        # para números.
        #
        # errors='coerce' transforma valores
        # inválidos em NaN.
        precos_invalidos = pd.to_numeric(
            tabela['preco_unitario'],
            errors='coerce'
        ).isna()

        # Faz a mesma validação para os custos.
        custos_invalidos = pd.to_numeric(
            tabela['custo'],
            errors='coerce'
        ).isna()


        # Verifica se existe algum preço inválido.
        if precos_invalidos.any():

            print("❌ VALORES DE PREÇO INVÁLIDOS")

            print("\nPreços inválidos:")

            # Percorre as linhas que possuem
            # preço inválido.
            for linha in tabela.index[precos_invalidos]:

                print(
                    f"   • Linha {linha + 2}: "
                    f"{tabela.loc[linha, 'preco_unitario']}"
                )


        # Verifica se existe algum custo inválido.
        if custos_invalidos.any():

            print("\nCustos inválidos:")

            # Percorre as linhas que possuem
            # custo inválido.
            for linha in tabela.index[custos_invalidos]:

                print(
                    f"   • Linha {linha + 2}: "
                    f"{tabela.loc[linha, 'custo']}"
                )


        # Caso exista algum valor inválido,
        # informa que a planilha precisa ser corrigida.
        if precos_invalidos.any() or custos_invalidos.any():

            print("\nCorrija os valores e tente novamente.")

            print("=" * 50)


        else:

            # Informa que os preços e custos
            # estão corretos.
            print("✅ PREÇOS E CUSTOS VÁLIDOS")


            # ==========================================
            #        VALIDAR CÓDIGOS DUPLICADOS
            # ==========================================

            # Procura produtos que possuam
            # o mesmo código mais de uma vez.
            codigos_duplicados = tabela[
                tabela['codigo'].duplicated(keep=False)
            ]


            # Verifica se encontrou algum código repetido.
            if not codigos_duplicados.empty:

                print("❌ CÓDIGOS DUPLICADOS ENCONTRADOS")

                print("\nCódigos repetidos:")

                # Obtém somente os códigos que
                # aparecem repetidamente.
                codigos_repetidos = (
                    codigos_duplicados['codigo'].unique()
                )

                # Percorre cada código duplicado.
                for codigo in codigos_repetidos:

                    # Conta quantas vezes aquele código
                    # aparece na planilha.
                    quantidade = (
                        tabela['codigo'] == codigo
                    ).sum()

                    # Mostra o código e sua quantidade.
                    print(
                        f"   • {codigo} → "
                        f"{quantidade} ocorrências"
                    )

                # Orienta o usuário a corrigir os códigos.
                print(
                    "\nCorrija os códigos duplicados "
                    "e tente novamente."
                )

                print("=" * 50)


            else:

                # Informa que nenhum código foi repetido.
                print("✅ NENHUM CÓDIGO DUPLICADO")

                # Mostra a quantidade de produtos encontrados.
                print(f"📊 Registros encontrados: {len(tabela)}")

                # Informa que a planilha está pronta.
                print("🚀 Planilha pronta para processamento.")

                print("=" * 50)


                # ==========================================
                #          CADASTRAR OS PRODUTOS
                # ==========================================

                # Verifica se foi definido um limite.
                if LIMITE_PRODUTOS is None:

                    # Caso o limite seja None,
                    # processa todos os produtos.
                    produtos_processar = tabela.index

                else:

                    # Caso exista um limite,
                    # processa somente a quantidade definida.
                    produtos_processar = tabela.index[
                        :LIMITE_PRODUTOS
                    ]


                # Mostra no terminal quantos produtos
                # serão realmente processados.
                print(
                    f"🛠️ Produtos selecionados para teste: "
                    f"{len(produtos_processar)}"
                )

                print("=" * 50)


                # Percorre cada produto selecionado.
                for linha in produtos_processar:

                    # Obtém o código do produto atual.
                    codigo = tabela.loc[linha, 'codigo']

                    try:

                        # ----------------------------------
                        # Código
                        # ----------------------------------

                        # Clica no campo de código.
                        #
                        # IMPORTANTE:
                        # x e y são SEMPRE minúsculos.
                        pyautogui.click(
                            x=744,
                            y=259
                        )

                        # Digita o código do produto.
                        pyautogui.write(
                            str(codigo)
                        )

                        # Passa para o próximo campo.
                        pyautogui.press('tab')


                        # ----------------------------------
                        # Marca
                        # ----------------------------------

                        # Digita a marca do produto.
                        pyautogui.write(
                            str(
                                tabela.loc[
                                    linha,
                                    'marca'
                                ]
                            )
                        )

                        # Passa para o próximo campo.
                        pyautogui.press('tab')


                        # ----------------------------------
                        # Tipo
                        # ----------------------------------

                        # Digita o tipo do produto.
                        pyautogui.write(
                            str(
                                tabela.loc[
                                    linha,
                                    'tipo'
                                ]
                            )
                        )

                        # Passa para o próximo campo.
                        pyautogui.press('tab')


                        # ----------------------------------
                        # Categoria
                        # ----------------------------------

                        # Digita a categoria do produto.
                        pyautogui.write(
                            str(
                                tabela.loc[
                                    linha,
                                    'categoria'
                                ]
                            )
                        )

                        # Passa para o próximo campo.
                        pyautogui.press('tab')


                        # ----------------------------------
                        # Preço unitário
                        # ----------------------------------

                        # Obtém o preço do produto.
                        preco = tabela.loc[
                            linha,
                            'preco_unitario'
                        ]

                        # Digita o preço do produto.
                        pyautogui.write(
                            str(preco)
                        )

                        # Passa para o próximo campo.
                        pyautogui.press('tab')


                        # ----------------------------------
                        # Custo
                        # ----------------------------------

                        # Obtém o custo do produto.
                        custo = tabela.loc[
                            linha,
                            'custo'
                        ]

                        # Digita o custo do produto.
                        pyautogui.write(
                            str(custo)
                        )

                        # Passa para o próximo campo.
                        pyautogui.press('tab')


                        # ----------------------------------
                        # Observação
                        # ----------------------------------

                        # Verifica se a coluna 'obs'
                        # existe na planilha.
                        if 'obs' in tabela.columns:

                            # Obtém a observação do produto.
                            obs = tabela.loc[
                                linha,
                                'obs'
                            ]

                            # Verifica se existe uma observação.
                            if not pd.isna(obs):

                                # Digita a observação.
                                pyautogui.write(
                                    str(obs)
                                )


                        # Passa para o próximo campo.
                        pyautogui.press('tab')

                        # Confirma o cadastro do produto.
                        pyautogui.press('enter')

                        # Aguarda o sistema processar
                        # o cadastro antes do próximo produto.
                        time.sleep(2)


                        # ----------------------------------
                        # REGISTRAR SUCESSO
                        # ----------------------------------

                        # Adiciona o código na lista
                        # de produtos cadastrados.
                        sucessos.append(codigo)

                        # Mostra no terminal que o produto
                        # foi processado.
                        print(
                            f"✅ Produto processado: {codigo}"
                        )


                    except Exception as erro:

                        # Se alguma exceção acontecer,
                        # adiciona o código à lista de erros.
                        erros.append(codigo)

                        # Mostra no terminal qual produto
                        # apresentou o erro.
                        print(
                            f"❌ Erro no produto "
                            f"{codigo}: {erro}"
                        )


                # ==========================================
                #              RELATÓRIO FINAL
                # ==========================================

                # Obtém a quantidade total de produtos
                # existente na planilha.
                total = len(tabela)

                # Conta quantos produtos foram cadastrados
                # com sucesso.
                quantidade_sucessos = len(sucessos)

                # Conta quantos produtos apresentaram erro.
                quantidade_erros = len(erros)


                # Verifica se existem produtos na planilha
                # para evitar divisão por zero.
                if total > 0:

                    # Calcula a porcentagem de sucesso.
                    taxa_sucesso = (
                        quantidade_sucessos / total
                    ) * 100

                    # Calcula a porcentagem de erro.
                    taxa_erro = (
                        quantidade_erros / total
                    ) * 100

                else:

                    # Caso a planilha esteja vazia,
                    # as taxas ficam em zero.
                    taxa_sucesso = 0
                    taxa_erro = 0


                # ==========================================
                #              EXIBIR RELATÓRIO
                # ==========================================

                print("\n" + "=" * 50)

                print("              RELATÓRIO FINAL")

                print("=" * 50)

                # Mostra a quantidade total de produtos.
                print(
                    f"📦 Total de produtos:        "
                    f"{total}"
                )

                # Mostra a quantidade de produtos
                # realmente selecionados para teste.
                print(
                    f"🛠️ Produtos processados:      "
                    f"{len(produtos_processar)}"
                )

                # Mostra a quantidade de produtos
                # cadastrados com sucesso.
                print(
                    f"✅ Cadastros realizados:     "
                    f"{quantidade_sucessos}"
                )

                # Mostra a quantidade de produtos
                # que apresentaram erro.
                print(
                    f"❌ Cadastros com erro:       "
                    f"{quantidade_erros}"
                )

                # Mostra a porcentagem de sucesso.
                print(
                    f"📈 Taxa de sucesso:          "
                    f"{taxa_sucesso:.1f}%"
                )

                # Mostra a porcentagem de erro.
                print(
                    f"📉 Taxa de erro:             "
                    f"{taxa_erro:.1f}%"
                )


                # ==========================================
                #          PRODUTOS CADASTRADOS
                # ==========================================

                # Verifica se existe pelo menos
                # um cadastro realizado.
                if sucessos:

                    print("\n✅ PRODUTOS CADASTRADOS:")

                    # Mostra todos os códigos
                    # cadastrados com sucesso.
                    for codigo in sucessos:

                        print(
                            f"   • {codigo}"
                        )


                # ==========================================
                #             PRODUTOS COM ERRO
                # ==========================================

                # Verifica se existe pelo menos
                # um produto com erro.
                if erros:

                    print("\n❌ PRODUTOS COM ERRO:")

                    # Mostra todos os códigos
                    # que apresentaram erro.
                    for codigo in erros:

                        print(
                            f"   • {codigo}"
                        )


                # ==========================================
                #              FINALIZAÇÃO
                # ==========================================

                # Finaliza o relatório.
                print("=" * 50)

                # Informa que a execução terminou.
                print(
                    "          ✅ EXECUÇÃO FINALIZADA"
                )

                print("=" * 50)



                print("=" * 50)
