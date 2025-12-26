import random
choices = {
    0: "stone",
    1: "scissors",
    2: "paper"
}
print("0 - stone")
print("1 - scissors")
print("2 - paper")
while True:
    computer_choice = random.randint(0, 2)
    player_choice = int(input("0-1-2 -> "))
    print(f"Computer chose {choices[computer_choice]}")
    if player_choice == computer_choice:
        print("draw")
    elif (player_choice == 0 and computer_choice == 1) or \
         (player_choice == 1 and computer_choice == 2) or \
         (player_choice == 2 and computer_choice == 0):
        print("you won!")
    else:
        print("computer won!")
    cont = input("Continue? (y/n) ")
    if cont.lower() != 'y':
        print("Thanks for game!")
        break