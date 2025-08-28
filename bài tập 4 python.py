print(" Welcome to the Guessing Game!")
print("You have $100. Each game costs $5 to play.")

import random
money = 100
total_win = 0
total_lose = 0
cost = 5
while True:
    print("Computer thinks a number from 1 to 100")
    comp_number = random.randint(1,100)

    level = int(input("choose level [1,2,3]?"))
    times = 10 if level == 1 else 5 if level ==2 else 3
    is_win = False

    for time in range(times):
        # If you don't have enough money, stop the game immediately.
        if money < cost:
            print("\nYou don’t have enough money to continue. Game Over!")
            exit()
        your_num = int(input("enter your guessing number # " + str(time + 1) + ": "))
        money -= cost
        if your_num == comp_number:
            print("you guessed right")
            is_win = True
            total_win += 1

        else:
            if your_num < comp_number:
                print("too low!")

            else:
                print("too high!")
            total_lose += 1

        if is_win and time +1 >= times:
            print("you are genius!!!!.")
        if time +1 >= times:
            print("Game over")

    print( "total lose", total_lose)
    print("total win", total_win)
    print("money left", money)


    # Game will end if you lost all money
    if money < cost:
        print("\nYou don’t have enough money to continue. Game Over!")
        break

    cont = input("Dare to you to play [yes/no]: ")
    if cont == 'no':
        print(f"\nEnd game")
        break
    elif cont =='yes':
        continue
    else:
        print("Please re-enter yes or no")
        cont = input("Dare to you to play [yes/no]: ")
        continue


