import os

restaurantes = [{'nome': 'Praça', 'categoria' : 'Japonesa', 'ativo':False},    #lista dicionario        #['Pizza', 'Bilu'] criar lista
                {'nome':'Pizza Suprema','categoria':'Pizza', 'ativo': True},
                {'nome': 'Cantina', 'categoria' : 'Italiano', 'ativo':False}]
                #chave   valor
                
                         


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
    '''Exibe as opções disponíveis no menu principal'''
   
    print("1. Cadastrar restaurante")
    print("2. Listar restaurante")
    print("3. Alternar estado do restaurante")
    print("4. Sair\n")
    
def finalizar_app():
   exibir_subtitulo("Finalizar app")
    
def voltar_menu_principal():
    '''Solicita uma tecla para voltar ao menu principal
    
    Outputs:
    - Retorna ao menu principal
    '''
    input("\nDigite uma tecla para voltar ao menu! ")
    main()
    
    
def opcao_invalida():
    ''' Exibe mensagem de opção inválida e retorna ao menu principal 
    
    Outputs:
    - Retorna ao menu principal
    '''
    print("Opcão inválida!\n")
    voltar_menu_principal()
    
def exibir_subtitulo(texto):
    ''' Exibe um subtítulo estilizado na tela 
    
    Inputs:
    - texto: str - O texto do subtítulo
    '''
    os.system('clear')
    linha = '*' * (len(texto) + 4)
    print(linha)
    print(texto)
    print(linha)
    print()    
    
   
def cadastrar_novo_restaurante():
    ''' Essa Função é responsável para cadastrar novos restaurantes'''
    '''
    Imputs
    - Nome do restaurante
    - Categoria do restaurante 
    
    Output:
    - Adiciona o restaurante na lista de restaurantes
    
    '''
    exibir_subtitulo("\nCadastro de novos restaurantes")
    nome_do_restaurante = input(f"Digite o nome do restaurante que deseja cadastrar: ")
    categoria = input(f"Digite a categoria do restaurante {nome_do_restaurante}:")
    dados_do_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    dados_do_restaurante = {"nome": nome_do_restaurante, "categoria":categoria, "ativo":False}
    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante {nome_do_restaurante} foi cadastrado com sucesso! ")
    voltar_menu_principal()
    
def listar_restaurantes():
    ''' Lista os restaurantes presentes na lista 
    
    Outputs:
    - Exibe a lista de restaurantes na tela
    '''
    exibir_subtitulo("Listando restaurantes")
    
    print(f'{'Nome do restaurante'.ljust(20)} | {'Categoria'.ljust(20)} | Estado')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'ativado'if restaurante['ativo'] else 'desativado'
        
        print(f' - {nome_restaurante.ljust(17)} | {categoria.ljust(20)} | {ativo}')
    
    voltar_menu_principal()
   
def alternar_estado_restaurante():
    ''' Altera o estado ativo/desativado de um restaurante 
    
    Outputs:
    - Exibe mensagem indicando o sucesso da operação
   '''
    exibir_subtitulo("Alternando estado do restaurante")
    nome_restaurante = input("Digite o nome do restaurante que deseja alternar o estado: ")
    restaurante_encontrado = False
        
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
                restaurante_encontrado = True
                restaurante['ativo'] = not restaurante['ativo']
                mensagem = f'O restaurante{nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante{nome_restaurante} foi desativado com sucesso'
                print(mensagem)
                
        if not restaurante_encontrado:
            print('O restaurante não foi encontrado!')         
      
        voltar_menu_principal()

def escolher_opcao():
    ''' Solicita e executa a opção escolhida pelo usuário 
    
    Outputs:
    - Executa a opção escolhida pelo usuário
    '''
    try:    #tenta executar
        opcao_escolhida = int(input("Escolha uma opção: "))
        # opcao_ecolhida = int(opcao_ecolhida)   

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
            
        else:
            opcao_invalida()
    except: #tenta executar
        opcao_invalida()
 
    
def main():
    ''' Função principal que inicia o programa '''
    os.system('clear')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()
    

if __name__ == '__main__': #tornar o progrma principal main
    main()
  
        
