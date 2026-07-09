import os

# restaurantes = ['Pizza', 'Sushi'] #lista

restaurantes = [{'nome':'Praça', 'categoria': 'Japonesa', 'ativo': False},
                {'nome':'Pizza Suprema', 'categoria': 'Pizza', 'ativo': True},
                {'nome':'Cantina', 'categoria': 'Italiana', 'ativo': False}
]

def exibir_nome_do_programa():
    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
""")

def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4. Sair\n')

def finalizar_app():
    #os.system('cls') #limpa terminal no windows
    #os.system('clear') #limpa terminal no mac e linux
    exibir_subtitulo('Finalizar APP')

def voltar_ao_menu_principal():
    input('\nDigite uma tecla para voltar ao menu principal ')
    main()

def opcao_invalida():
    print('Opção inválida\n')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    os.system('clear')
    linha = '*' * (len(texto) ) #len pega a quantidade de letras
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurate():
    ''' Essa função é responsável por cadastrar novo restaurante

    Inputs:
    - Nome do restaurante
    - Categoria

    Outputs:
    - Adiciona um novo restaurante a lista de restaurantes

    ''' #docstring usa 3 aspas simples antes e 3 depois
    exibir_subtitulo("Cadastro de novos restaurantes")
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar\n')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}:')
    dados_do_restaurante = {'nome':nome_do_restaurante, 'categoria':categoria , 'ativo': False}
    restaurantes.append(dados_do_restaurante) #append inclui um item no fim da lista
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso')
    voltar_ao_menu_principal()

def listar_restaurantes():
    exibir_subtitulo('Listando os restaurantes')

    print(f'{'Nome do restaurante'.ljust(20)} | {'Categoria'.ljust(20)} | {'Status'}')

    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'ativado' if restaurante['ativo'] else 'desativado'
        print(f'{nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}') #.ljust(20) deixa espaços
        #print(f'.{restaurante}')
    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    exibir_subtitulo('Alternando estado restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alternar estado?')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante[
                'ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso' #if ternario

            print(mensagem)
    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')

    voltar_ao_menu_principal()

def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        # opcao_escolhida = int(opcao_escolhida) outra opção de casting

        if opcao_escolhida == 1:
            cadastrar_novo_restaurate()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()

    except:
        opcao_invalida()

def main():
    ''' Função principal que inicia o programa '''
    os.system('clear')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':  # quero que esse seja o arquivo principal. quando a gente roda um programa python o interpretador ele cria uma variavel chamada name,
    main()                  #se o nome for main, significa que esse codigo nao vai ser importado por outros scripts python e ele vai ser programa principal.



#camelCase PascalCase snake_case kebab-case python utiliza o snake_case(variaveis, funções e métodos) e SCREAMING_SNAKE_CASE para constantes E PascalCase para classes
#aspas triplas """ """ tem o mesmo efeito do \n só qe tem qe digitar enter para quebra de linhas se der 3 quebras de linha no programa tamem tera 3
#fsymbols é o site que pega o ASCII art acima
# a , concatena strings


# Criação das Variáveis
#nome = 'Lais'
#idade = 24

# Abordagem mais simples
#print('Meu nome é',nome,'e tenho',idade,'anos.')

# Abordagem do f-string
#print(f'Meu nome é {nome} e tenho {idade} anos.')  interpolação com f-string

# Abordagem do .format()
#print('Meu nome é {} e tenho {} anos.'.format(nome,idade)) interpolação com .format()

# Abordagem da % (Formatação de String Antiga - Python 2)
#print('Meu nome é %s e tenho %i anos.'%(nome,idade))
#print(type()) verifica o tipo da variavel
# a palavra pass ela passa pra nao dar erro