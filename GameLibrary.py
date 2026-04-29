import random
import time

def frontpage():

    #FrontPage
    print("Welcome to GameLibrary!")
    print("To play a game, type the Gamenumber and press enter.")

    while True:
        print ("""Choose a game from the list below!
        (1) - Number guessing game
        (2) - Rock Paper Scissors
        (3) - Lunagame
        (4) - Bar Lucia
        (5) - Go to work
        (6) - Charity
        (7) - Hangman""")

        game_choice = input("let's play game number: ")

        if game_choice == "1":
            arvaanumero()
        elif game_choice == "2":
            rockpaperscissors()
        elif game_choice == "3":
            lunagame()
        elif game_choice == "4":
            casino_lucia()
        elif game_choice == "5":
            mene_toihin()
        elif game_choice == "6":
            lahjoita_rahaa()
        elif game_choice == "7":
            hirsipuu()
        else:
            print("\nPlease select a game by typing a number.")
            continue
        

def arvaanumero():
#Pelissä arvataan tietokoneen arpomaa numeroa

    print("""----------------------------------------
Welcome to the number guessing game!
----------------------------------------""")
    
    while True:

        try:
            valittu_max = int(input("How hard of a game you want? Enter highest number: "))
        except ValueError:
            print("You didn't input a number, using default number 100.")
            valittu_max = 100    

        secret_number = (random.randint(1,valittu_max))
        guess_count = 0
        guess_list = []



        while True:

            try:
                print(f"Guess a number 1-{valittu_max}")
                guess = int(input("My guess is: "))
                guess_count += 1
                guess_list.append(guess)
            except ValueError:
                    print("I did not understand. Please enter only numbers!")
                    continue
            if guess < secret_number:
                print ("My number is bigger!")
                print ("--------------------")
            elif guess > secret_number:
                print ("My number is smaller!")
                print ("--------------------")
            else:
                if guess_count == 1:
                    print("--------------------")
                    print ("You guessed right on the first try!!")
                else:
                    print("--------------------")
                    print ("You guessed right!")    
                    print (f"You guessed {guess_count} times.")
                print(f"Your guesses were: {guess_list}")

                uusi_peli = input("Do you want to play again? Y/N :").lower()
                if uusi_peli == "n":
                    print("Thanks for playing! ByeBye!\n")
                    return
                elif uusi_peli == "y":
                    print("Alright, Let's play again!")
                    break
                else:
                    print("i did not understand. answer only Y/N")

    
##############################################################


def rockpaperscissors():
#Pelissä pelataan RockPaperScissors

    player_score = 0
    computer_score = 0

    choices = ["rock", "paper", "scissors"]

    while True:
        
        player_choice = input("Rock, paper, scissors?: ").lower()
        if player_choice == "exit":
            break
        elif player_choice not in choices:
            print("You typed something wrong, try again.")
            continue
        computer_choice = random.choice(choices)

        print(f"{computer_choice}!")

        if player_choice == computer_choice:
            print("Tie!")

        elif player_choice == "rock" and computer_choice == "scissors" or player_choice == "paper" and computer_choice == "rock" or player_choice == "scissors" and computer_choice == "paper":
            player_score += 1
            print("You win!")
            
        else:
            computer_score += 1
            print("You lose!")
        print(f"You: {player_score}. Me: {computer_score}\nType 'exit' to return to frontpage.\n")


#############################################################


def lunagame():

    def luna_win():
        print("Luna likes so much")
        time.sleep(3)
        print("You win!")
        time.sleep(3)
        return


    print("You just woke up and see Luna")
    valinta = input("Would you like to give Luna belly rubs? (Yes/No) ").lower()
    if valinta == "yes":
        luna_win()
    elif valinta == "no":
        print("Are you sure? ")
        valinta = input("Luna will be so sad without belly rubs. Do you want to give Luna belly rubs? (Yes/No) " ).lower()
        if valinta == "yes":
            luna_win()
        elif valinta == "no":
            print("......")
            time.sleep(3)
            print("......")
            time.sleep(3)
            print("......")
            time.sleep(10)
            while True:
                valinta = input("Give Luna belly rubs? (Yes/**) ").lower()
                if valinta == "yes":
                    print("Luna is so happy she is going to sing all night!")
                    time.sleep(3)
                    print("You win!")
                    time.sleep(3)
                    return  
        else:
            print("You got confused and farted! Luna got scared and ran away.")
            time.sleep(3)
            print("You lose!")
            time.sleep(3)
    else:
        print("You got confused and farted! Luna got scared and ran away.")
        time.sleep(3)
        print("You lose!")
        time.sleep(3)


#############################################################


def tallenna_rahat(amount):
    with open("saldo.txt", "w") as file:
        file.write(str(round(amount, 2)))

def lataa_rahat():
    try:
        with open("saldo.txt", "r") as file:
            return round(float(file.read()), 2)
    except (FileNotFoundError, ValueError):
        return 100.0


#########################################################


def casino_lucia():

    money = lataa_rahat()

    print("You step into a shady bar, full of mysterious characters...")
    time.sleep(1)
    print("You sit at an old wooden table and a white cat with one eye sits opposite of you...")
    time.sleep(1)
    print("My name is Lucia. Meow... Wanna play some games?")

    while True:

        if money <= 0:
            time.sleep(3)
            print("\nYou spot something on the ground. A 10$ bill!")
            money += 10
            time.sleep(3)

        print (f"""\nYou have {money:.2f}$ in your wallet""")
        gamechoice = (input("""type 'exit' to leave the bar\n(1) Dice game\n(2) Slots\nLet's play: """)).lower()

        if gamechoice == "exit":
             print("You get up and leave the bar")
             tallenna_rahat(money)
             return()
        elif gamechoice == "1":
            print("\nThis the dice game OK MEO?...")
            money = noppapeli(money)
        elif gamechoice == "2":
            money = tuplapotti(money)
        else:
            print("Lucia looks a you with her one eye...\nMEOW! Don't you know how to speak?!\nType the game number!")
            continue


def noppapeli(money):


    while True:

        if money <= 0:
            print("\n hahaha meow! You are broke! get out of my bar!")
            tallenna_rahat(money)
            return money
        print(f"""\nIf you get a higher number than me you win\nIf not... MeoMeow...\nWallet {money:.2f}$""")    

        playgame = input("Play? (Y/N)?: ").lower()

        if playgame == "y":
            try:
                bet_amount = int(input("Choose your bet: "))
            except ValueError:
                print("Enter a valid number.")
                continue

            if bet_amount > money:
                print(f"You don't have enough money!\nWallet {money:.2f}$")
                continue
            if bet_amount < 1:
                print("meow hahaha! Minimum is 1$")
                continue
            money -= bet_amount

            computer_dice = random.randint(1,7)
            if computer_dice > 6:
                computer_dice = 6
                print("Lucia kisses the dice...")
                time.sleep(3)
            player_dice = random.randint(1,6)

            print(f"Lucia rolled a {computer_dice}!")
            time.sleep(2)
            print(f"You rolled a {player_dice}!")
            time.sleep(2)

            if computer_dice > player_dice:
                print("You lose!")
            elif computer_dice < player_dice:
                money += bet_amount*2
                print("You win!")
            else:
                money += bet_amount
                print("It's a tie!")

        elif playgame == "n":
            print("Want to play something else meow?...")
            tallenna_rahat(money)
            return money
        else:
            print("Type only 'Y' or 'N'")


def tuplapotti(money):

    print("\nYou get up and go towards flashing lights in the bar corner...")
    time.sleep(1)
    print("Tuplapotti slot machine!")
    print("💎💎💎=MEGA WIN!🔔🔔🔔=JACKPOT!")
    symbols = ["🍒", "🍒", "🍊", "🍇", "🍏", "🍉", "💎", "🔔",]   

    #tuplaus
    doubling_symbols = ["h", "t", "|"]
    doubling_prosent = [48, 48, 4]

    while True:
        print(f"Wallet {money:.2f}$")
        playgame = input("Play Tuplapotti? (Y/N)?: ").lower()
        
        if playgame == "y":
            win = 0
            while True:
                if money <= 0.99:
                    print("\nMeow... You're out of coins. *Clink*\nLucia gives you some change.")
                    money += 2
                    
                print(f"\nWallet {money:.2f}$")
                bet_input = input("Type 'Exit' to exit.\nChoose your bet: ").lower()

                if bet_input == "exit":
                    print("\nYou walk away from Tuplapotti.")
                    tallenna_rahat(money)
                    return money
                
                #tuplaus
                if bet_input == "x" and win == 1:

                    money -= doubling_amount

                    doubling_emojis = {"h": "👑", "t": "🐈", "|": "⚡"}

                    while True:
                        print(f"\nDOUBLE OR NOTHING Heads=👑 tails=🐈\nWallet {money:.2f}")
                        print(f"Current winnings {doubling_amount:.2f}$ Chance to win {doubling_amount * 2:.2f}$")
                        doubling_choice = input("'C' to collect winnings\nMeow... Heads or Tails? (H/T): ").lower()

                        if doubling_choice == "c":
                            print(f"You cash out {doubling_amount:.2f}")
                            money += doubling_amount
                            win = 0
                            break
                        
                        if doubling_choice not in ["h", "t"]:
                            print("Invalid input.")
                            continue

                        doubling_result = random.choices (doubling_symbols, weights = doubling_prosent, k=1)[0]

                        emoji_result = doubling_emojis[doubling_result]

                        time.sleep(1)
                        if doubling_choice == doubling_result:
                            print("Lucia throws the coin...")
                            time.sleep(2)
                            print(f"{emoji_result}")
                            time.sleep(1)
                            doubling_amount *= 2
                            print(f"You win {doubling_amount:.2f}$")
                            time.sleep(1)
                            continue

                        elif doubling_result == "|":
                            print("Lucia throws the coin really high...")
                            time.sleep(3)
                            print (f"{emoji_result}")
                            time.sleep(1)
                            print("The coin landed sideways!\nHow unlucky... meomeo")
                            time.sleep(1)
                            win = 0
                            break

                        else:
                            print("Lucia throws the coin...")
                            time.sleep(2)
                            print(f"{emoji_result}")
                            time.sleep(1)
                            print("Meow... i'll take that...\nbetter luck next time.")
                            time.sleep(1)
                            win = 0
                            break

                    continue


                try:
                    bet_amount = int(bet_input)
                except ValueError:
                    print("Enter a valid number, 'x' or 'exit'.")
                    continue

                if bet_amount > money:
                    print(f"You don't have enough money!\nWallet {money:.2f}$")
                    continue
                if bet_amount < 1:
                    print("Minimum bet is 1$")
                    continue

                money -= bet_amount
                current_win = 0

                roll1 = random.choice(symbols)
                roll2 = random.choice(symbols)
                roll3 = random.choice(symbols)

                print("|**|**|**|")
                time.sleep(1)
                print(f"|{roll1}|**|**|")
                time.sleep(1)
                print(f"|{roll1}|{roll2}|**|")
                time.sleep(1)
                print(f"|{roll1}|{roll2}|{roll3}|")
                time.sleep(1)
                
                if roll1 == roll2 == roll3 == "🔔":
                    current_win = bet_amount * 50
                    print(f"***JACKPOT***\nYOU WIN {bet_amount * 50:.2f}$\n***JACKPOT***")
                elif roll1 == roll2 == "🔔" or roll1 == roll3 == "🔔" or roll2 == roll3 == "🔔":
                    current_win = bet_amount * 7
                    print(f"You win {bet_amount * 7:.2f}$")
                elif roll1 == roll2 == roll3 == "💎":
                    current_win = bet_amount * 25
                    print(f"***MEGA WIN***\nYOU WIN {bet_amount * 25:.2f}$\n***MEGA WIN***")
                elif roll1 == roll2 == "💎" or roll1 == roll3 == "💎" or roll2 == roll3 == "💎":
                    current_win = bet_amount * 4
                    print(f"You win {bet_amount * 4:.2f}$")
                elif roll1 == roll2 == roll3 == "🍒":
                    current_win = bet_amount
                    print(f"You win {bet_amount:.2f}$")
                elif roll1 == roll2 == "🍒" or roll1 == roll3 == "🍒" or roll2 == roll3 == "🍒":
                    current_win = bet_amount * 0.2
                    print(f"You win {bet_amount * 0.2:.2f}$")
                elif roll1 == roll2 == roll3 == "🍊":
                    current_win = bet_amount * 7
                    print(f"You win {bet_amount * 7:.2f}$")
                elif roll1 == roll2 == "🍊" or roll1 == roll3 == "🍊" or roll2 == roll3 == "🍊":
                    current_win = bet_amount * 1.2
                    print(f"You win {bet_amount * 1.2:.2f}$")
                elif roll1 == roll2 == roll3:
                    current_win = bet_amount * 10
                    print(f"***BIG WIN***\n{bet_amount * 10:.2f}$\n***BIG WIN***")
                elif roll1 == roll2 or roll1 == roll3 or roll2 == roll3:
                    current_win = bet_amount * 1.6
                    print(f"You win {bet_amount * 1.6:.2f}$")

                if current_win > 0:
                    money += current_win
                    doubling_amount = current_win
                    win = 1

                else:
                    print("No win this time.")
                    win = 0
                
                #tuplaus
                if win == 1:
                    print("\nMeow... Wanna try your luck?\nLucia offers to flip a coin.\nType 'X' to double")

        elif playgame == "n":
                print("Want to play something else meow?...")
                tallenna_rahat(money)
                return money
        else:
                print("Type only 'Y' or 'N'")
                continue


########################################################## 


def mene_toihin():
    money = lataa_rahat()

    while True:

        print(f"Wallet {money:.2f}$")
        work = input("Go to work? (Y/N): ").lower()
        if work == "y":
            money += 10
            tallenna_rahat(money)
            print("You go to work and get 10$")
        elif work == "n":
            print("That's enough work!")
            return
        else:
            print("Type 'y' or 'n'")
            continue

########################################################## 


def lahjoita_rahaa():
    money = lataa_rahat()

    while True:
        
        print(f"Wallet {money:.2f}$")
        donate = input("Do you want to donate 1$? (Y/N): ").lower()
        if donate == "y":
            if money >= 1:
                print("Thank you!")
                money -= 1
                tallenna_rahat(money)
            else:
                print("You can't donate what you don't have!")
        elif donate == "n":
            print("goodbye")
            return
        else:
            print("Type 'y' or 'n'")
            continue


##########################################################


def hirsipuu():

    while True:
        play_game = input("Do you want to play hangman? (Y/N): ")
        if play_game == "y":

            hirsipuu_kuvat = [
            # Index 0: 0 elämää jäljellä (Häviö)
            r"""
             +---+
             |   |
             O   |
            /|\  |
            / \  |
                 |
            =========
            """,
            # Index 1: 1 elämä jäljellä
            r"""
             +---+
             |   |
             O   |
            /|\  |
            /    |
                 |
            =========
            """,
            # Index 2: 2 elämää jäljellä
            r"""
             +---+
             |   |
             O   |
            /|\  |
                 |
                 |
            =========
            """,
            # Index 3: 3 elämää jäljellä
            r"""
             +---+
             |   |
             O   |
            /|   |
                 |
                 |
            =========
            """,
            # Index 4: 4 elämää jäljellä
            r"""
            +---+
            |   |
            O   |
            |   |
                |
                |
            =========
            """,
            # Index 5: 5 elämää jäljellä
            r"""
            +---+
            |   |
            O   |
                |
                |
                |
            =========
            """,
            # Index 6: 6 elämää jäljellä (Pelin alku)
            r"""
            +---+
            |   |
                |
                |
                |
                |
            =========
            """]

            words = ["FATTY", "LUNA", "LUCIA", "CAT", "KITTEN", "WHISKERS", "PAWS", "MEOW", "TAIL", "SMELLY",
            "SCRATCH", "CLAWS", "CASINO", "DICE", "JACKPOT", "ROULETTE", "GAMBLE", "COIN", "WALLET", "SPICY",
            "CHIPS", "POKER", "SLOTS", "BET", "DEALER", "WINNER", "PYTHON", "CODE", "COMPUTER", "KEYBOARD", "CHILI",
            "SCREEN", "FRUSTRATING", "LOOP", "FUNCTION", "HANGMAN", "GAME", "DEVELOPER", "TIGER", "LION", "ELEPHANT",
            "MONKEY", "SPIDER", "FOREST", "MOUNTAIN", "OCEAN", "RIVER", "DESERT", "EAGLE", "SHARK", "HOUSE",
            "CASTLE", "BRIDGE", "TRAIN", "AIRPLANE", "ROCKET", "PLANET", "GALAXY", "UNIVERSE", "GUITAR", "PIANO",
            "MUSIC", "RHYTHM", "JAZZ", "PUZZLE", "ZIGZAG", "MYTH", "SPHINX", "QUARTZ", "OXYGEN","GRASSHOPPER",
            "PIXEL", "YACHT", "ZEBRA", "VAMPIRE", "ZOMBIE", "DRAGON", "WIZARD", "MAGIC", "BUG", "THOR", "LOKI", "HAMMER",
            "SWORD", "SHIELD", "ARMOR", "POTION", "QUEST", "HERO", "VILLAIN", "MONSTER", "TREASURE", "SECRET", "BATMAN",
            "MYSTERY", "JOURNEY", "ADVENTURE", "DANGER", "COURAGE", "WISDOM", "SHADOW", "LIGHT", "THUNDER", "LIGHTNING"]

            wrong_guess_list = []
            
            secret_word = random.choice(words)
            game_state = ["_"] * len(secret_word)

            lives = 6
            print (f"I'm thinking of a word with {len(secret_word)} letters.")

            while True:
                print(hirsipuu_kuvat[lives])
                print (f"Lives left: {lives}")
                print (" ".join(game_state))
                player_guess = input("\nGuess a letter: ").upper()

                if len(player_guess) != 1 and player_guess != secret_word:
                    print("That's not my word.")
                    lives -= 1
                    if lives <= 0:
                        (print(f"You are out of lives! You lose!\nMy word was '{secret_word}'."))
                        print(hirsipuu_kuvat[lives])
                        break
                    continue

                elif player_guess == secret_word:
                    print(f"My word was {secret_word}! You win!")
                    break

                elif player_guess in wrong_guess_list or player_guess in game_state:
                    print("You already tried that!")
                    continue

                elif player_guess in secret_word:
                    print("correct")
                    for i in range(len(secret_word)):
                        if secret_word[i] == player_guess:
                            game_state[i] = player_guess

                else:
                    print("incorrect")
                    wrong_guess_list.append(player_guess)
                    lives -= 1
                    if lives <= 0:
                        (print(f"You are out of lives! You lose!\nMy word was '{secret_word}'."))
                        print(hirsipuu_kuvat[lives])
                        break
                
                if "_" not in game_state:
                    print (" ".join(game_state))
                    print(f"My word was '{secret_word}' You Win!")
                    break
                print(f"Wrong letters: {wrong_guess_list}")

        elif play_game == "n":
            print("Quitting hangman...")
            break
        else:
            print("Type only 'Y' or 'N'")
            continue


##########################################################



frontpage()