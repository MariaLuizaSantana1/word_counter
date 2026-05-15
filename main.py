from contador_palavras import ContadorDePalavras
from contador_letras import ContadorDeLetras


def menu_principal():
   print("""
=============================================================================
                               Contadores 
=============================================================================
          
[1] Contador de Palavras
[2] Contador de Letras
[0] Sair

O que deseja fazer?""")
   

def processador_de_contador(classe_contador: type, tipo_contador: str, tipo_dado: str):
   while True:
      print(f"""
====================== Contador de {tipo_contador} ========================
                        
Digite uma {tipo_dado}(Digite 0 para voltar):""")
      dado = input().strip()
      if dado != "0":
         contador = classe_contador(dado)
         print(contador)
         print(f"O número de {tipo_contador} digitadas foi: {contador.contar()}")
         input("\nPressione ENTER para continuar_ ")
      else:
          break
      


if __name__ == "__main__":
   while True:
      menu_principal()
      try:
         resposta = int(input())
         if resposta == 1:
            tipo_contador = "palavras"
            tipo_dado = "frase"
            processador_de_contador(ContadorDePalavras, tipo_contador, tipo_dado)
               
         elif resposta == 2:
            tipo_contador = "letras"
            tipo_dado = "palavra"
            processador_de_contador(ContadorDeLetras, tipo_contador, tipo_dado)

         elif resposta == 0:
            print("Você saiu.")
            break
         
         else:
            print("Opção inválida")

      except ValueError:
         print("Opção inválida! Digite um número.")



        