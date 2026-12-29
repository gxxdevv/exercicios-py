# Source - https://codereview.stackexchange.com/q/301748
# Posted by Gustavo Guilherme, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-29, License - CC BY-SA 4.0

# versão atualizada após 6 meses a mais de experiência 
# obs: so nao pus tkinder pq não tem como por no mobile

import random 
import operator #adicionado
import os # adicionado
from mpmath import mp #preguiça de digitar todo pi...

#sugestão do "Chris" em um comentário
operacoes = {
    '+': operator.add,
    '-': operator.sub,  
    '*': operator.mul,   
    '/': operator.truediv   
}

#adicionado por facilidade
def deseja_continuar(pergunta):
    return input(pergunta).strip().lower() not in {"não", "nao", "nn", "n"}

#adicionado por facilidade
def espere(mensagem="digite enter para continuar..."): 
    input(mensagem)

#adicionado para beleza visual
def limpar():
    os.system("cls" if os.name == "nt" else "clear")   

def calculadora():
    limpar()
    while True:
        #todo bloco abaixo removido
        """
        print("+ soma")
        print("- subtração")
        print("/ divisão")
        print("* multiplicação")
        """
        
        #todo bloco abaixo remasterizado
        print("\n=== CALCULADORA ===") 
        try: # adição de tratamentos de erro
            num1 = float(input("digite um número: "))
            print("\n===================")
            num2 = float(input("digite outro número: "))
        except ValueError:
            print("\n===================")
            print("digite apenas números: ")
            continue;
            
        limpar()
        print("===================")
        operacao = input("Digite o operador (+, -, /, *): ") #texto mudado        
        
        try:
            resultado = operacoes[operacao](num1,num2)
        except KeyError:
            print("\n===================")
            print("operação inválida")
            continue
        except ZeroDivisionError:
            print("\n===================")
            print("não existe divisão por zero")
            continue
        
        limpar()
        print("\n=== RESULTADO ===")
        print(f"o restado é: {resultado}")
        

        if not deseja_continuar("deseja fazer mais contas? "):
            print("adeus!")
            break


def joguinho():
    while True:
        limpar()
        num_jog = random.randint(1,1000)
        
        for i in range(9, -1, -1): #adição do for
            # comentário pra dizer que é inutil comentar o óbvio
            #bloco inteiro abaixo remasterizado
            print("\n=== JOGUINHO ===")            
            try: #adição de tratamento de erros
                print("===============")
                opcao_jog = int(input("Vamos ver se você acerta o número: "))
            except ValueError:
                print("===============")
                print("digite somente números")
                continue
            
            if opcao_jog > num_jog:
                print("===============")
                print("número menor")
                print(f"chances: {i}")
            elif opcao_jog < num_jog:
                print("===============")
                print("número maior")
                print(f"chances: {i}")
            else:
                print("===============")
                print("ACERTOU!!")
                break
            
            if i == 0:
                print("===============")
                print("você perdeu")
                print(f"o número era: {num_jog}")
                break
        
          
        if not deseja_continuar("deseja jogar de novo? "):
            print("adeus!")
            break
            
#bloco abaixo removido
#python não é JS pra ter função de uma linha
"""       
def adeus():
    print("Muito obrigado por usar o programa. Adeus!")
"""
    
def menu():
    while True:
        limpar()
        #bloco abaixo remasterizado
        print("=== MENU INICIAL ===") 
        print("O que deseja fazer?")
        print("1 => usar a calculadora?")
        print("2 => jogar um joguinho?")
        print("3 => sair do programa?")
        
        #virou input para evitar 3.14001 e cair em true
        opcao_menu = input("digite 1, 2 ou 3: ")
        
        #não sei pq usei match case na calculadora e aqui não kkkk
        match opcao_menu:
            case "1":
                calculadora()
                
            case "2":
                joguinho()
                
            case "3":
                print("Muito obrigado por usar o programa. Adeus!")
                break
                
            case "3.14":
                limpar()
                print("Calma... PI?")
                mp.dps = 105 #preguiça de digitar tudo
                print(str(mp.pi)[:102]) #depois de virar dev, você quer automatizar tudo...
                print("Gustavo diz:  Muito obrigado a todos que usaram o programa, que Deus abençoe a vida de vocês!")
                print("Gustavo diz: depois de meses, crescemos um pouco mais, mas ainda falta muito") #adicionado
                break
            
            case _:
                print("opção inválida!")
                espere()
                  
if __name__ == "__main__": #adição nova
    menu()