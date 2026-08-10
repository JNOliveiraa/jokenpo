import random

def main():
      print("=== Pedra, Papel ===")
      print("Escolhas possíveis: pedra, papel ou tesoura")
      print("Digite 'sair' para encerrar o jogo\n")

      pontos_jogador = 0 
      pontos_computador = 0

      opcoes = ["pedra", "papel", "tesoura"]

      while True:
            jogador = input("Sua escolha: ").lower().strip()

            if jogador == "sair": 
                  print("\n=== Placar Final ===")
                  print(f"Você: {pontos_jogador}")
                  print(f"computador: {pontos_computador}")
                  print("Obrigado por jogar!")
                  break