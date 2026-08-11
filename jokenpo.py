import random

def main():
      print("=== Pedra, Papel ou tesoura ===")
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

            if jogador not in opcoes: 
                  print("Opção inválida! Digite pedra, papel ou tesoura. \n")
                  continue

            computador = random.choice(opcoes)
            print(f"computador escolheu: {computador}")

            if jogador == computador: 
                  print("Empate!\n")
            elif (jogador == "pedra" and computador == "tesoura") or \
                 (jogador == "papel" and computador == "pedra")  or \
                 (jogador == "tesoura" and computador == "papel"):
                  print("Você ganhou essa rodada! \n")
                  pontos_jogador += 1
            else:
                  print("Computador ganhou essa rodada!\n")
                  pontos_computador += 1

            print(f"Placar atual → você: {pontos_jogador} | Computador: {pontos_computador}\n")


if __name__ == "__main__":
    main()