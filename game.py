room= 'starting'
coins = 0
game_running = True

while game_running:
    if room == 'starting' : 
        print("You find yourself in a small dark room. 3 doors only one leads you to safety. 1 door leads you to a Warden. another door leads you to a angry enderman and only the other door leads you to the possibility of life.")
        answer = input("Now what is your name youngling? ")
        print("Welcome to your most likely demise, " + answer + "!")
        print("Choose a door (1-3)")

        answer=input("1-3: ")
        if answer == "1":
            room = "DOOR1"
        elif answer == "2":
            room = "DOOR2"
        else:
            room = "DOOR3"
        if room == "DOOR3": 
                print("Uh oh a enderman mauled you to your death.")
                print("GAME OVER")
                game_running = False
        elif room == "DOOR2":
                print("Whoops you picked the door with the Warden!")
                print("GAME OVER")
                game_running = False
        else:
                print("You chose right!")
                print("What you do next decides if u win or if u die.")
                print("In theme with the 3 doors you must answer the Monty Hall question.")
                print("Your on a game show and given the choice of 3 doors, behind one is a car and the other 2 a goat.")
                print("your pick number 1 and the host reveals that behind door 3 is a goat and asks if you wan't to switch your choice")
                print("Does switching give u a higher chance of getting the car?")
        answer = input("Y or N: ").lower()
        if answer == "Y".lower():
            print("Right choice youngling, you live this time.")
            game_running = False
        elif answer == "N".lower():
            print("Wrong choice you will now fall to your demise!")
            print("1")
            print("2")
            print("3")
            print("Game Over!")
            game_running = False

