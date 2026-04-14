# David Lung
# 4/4/2026
# This game will allow the user to choose from 4 mini games to play

from time import sleep
from random import randint

#return: 1 int for choice
#Parameters: game name
#TO get the mini-game selection
def GameMenu():
    #Declare and initialize variables
    choice = 0
   
    while choice < 1 or choice > 3:
        try:
            #Display Menu
            print("1) See Rules\n2) Play Game\n3) Return to Main Menu\n")
            #Prompt for choice
            choice = int(input("Please choose from the menu: "))
            if choice < 1 or choice > 3:
                print("Please enter only 1,2, or 3\n")

        except ValueError:
            print("\nMust type a number\n")
 
    #return choice
    return choice

#return: integer
#paramenters: none
#purpose: generated a random number  1-6 for dice roll


def sideOne():
    print(" ___________")
    print("|           |")
    print("|    ---    |")
    print("|   |   |   |")
    print("|    ---    |")
    print("|___________|")


def sideTwo():
    print(" ___________")
    print("|       _   |")
    print("|      |_|  |")
    print("|   _       |")
    print("|  |_|      |")
    print("|___________|")

    
def sideThree():
    print(" ___________")
    print("|        _  |")
    print("|     _ |_| |")
    print("|  _ |_|    |")
    print("| |_|       |")
    print("|___________|")


def sideFour():
    print(" ___________")
    print("|  _    _   |")
    print("| |_|  |_|  |")
    print("|  _    _   |")
    print("| |_|  |_|  |")
    print("|___________|")


def sideFive():
    print(" ___________")
    print("|  _     _  |")
    print("| |_| _ |_| |")
    print("|  _ |_| _  |")
    print("| |_|   |_| |")
    print("|___________|")


def sideSix():
    print(" ___________")
    print("|  _    _   |")
    print("| |_|  |_|  |")
    print("|  _    _   |")
    print("| |_|  |_|  |")
    print("|  _    _   |")
    print("| |_|  |_|  |")
    print("|___________|")

def RollDice():
    #decalare variables
    diceNumber = 0
    #generate random number
    diceNumber = randint(1,6)
    
    #display dice
    if diceNumber == 1:
        sideOne()
    elif diceNumber == 2:
        sideTwo()
    elif diceNumber == 3:
        sideThree()
    elif diceNumber == 4:
        sideFour()
    elif diceNumber == 5:
        sideFive()
    elif diceNumber == 6:
        sideSix()
    #return dice num
    return diceNumber

def LoadEasy():
    QListE = [
        ["What is 15 + 27?", ["32", "42", "52", "41"], "B"],
        ["Which number is a multiple of 5?", ["12", "24", "35", "41"], "C"],
        ["How many sides does a hexagon have?", ["5", "6", "7", "8"], "B"],
        ["What is 100 divided by 4?", ["20", "25", "30", "50"], "B"],
        ["What is the value of 3 squared?", ["6", "9", "12", "27"], "B"],
        ["What is 7 times 7?", ["48", "54", "56", "64"], "C"],
        ["How many minutes are in 2 hours?", ["60", "90", "120", "150"], "C"],
        ["Which of these is an even number?", ["11", "17", "22", "33"], "C"]
        ]
    return QListE
    
def LoadModerate():
    QLISTM = [
        ["What is the square root of 144?", ["12", "14", "16", "22"], "A"],
        ["Solve for x: 2x + 10 = 30", ["5", "10", "15", "20"], "B"],
        ["What is 15% of 200?", ["20", "25", "30", "40"], "C"],
        ["How many degrees are in a right angle?", ["45", "90", "180", "360"], "B"],
        ["What is the next prime number after 7?", ["9", "11", "13", "15"], "B"],
        ["What is the value of 2^5?", ["16", "32", "64", "128"], "B"],
        ["Calculate using order of operations: 5 + 2 \times 10", ["25", "70", "20", "50"], "A"],
        ["What is the perimeter of a rectangle with length 5 and width 3?", ["8", "15", "16", "20"], "C"]
        ]
    return QLISTM

def LoadHard():
    QListH = [
        ["What is the value of \\pi to two decimal places?", ["3.12", "3.14", "3.16", "3.18"], "B"],
        ["Solve for x: x^2 - 5x + 6 = 0", ["x=2,3", "x=1,6", "x=-2,-3", "x=5,1"], "A"],
        ["What is the area of a circle with a radius of three",["three pi", "six pi", "nine pi", "twelve pi"],"C"],
        ["What is the log base 10 of 1,000?", ["2", "3", "4", "10"], "B"],
        ["In a right triangle, if sides a=3 and b=4, what is the hypotenuse c?", ["5", "6", "7", "25"], "A"],
        ["What is the value of 0! (zero factorial)?", ["0", "1", "Infinity", "Undefined"], "B"],
        ["Solve for x: 3(x - 4) = 15", ["7", "8", "9", "10"], "C"],
        ["What is the slope of the line represented by y = 3x + 7?", ["3", "7", "-3", "1/3"], "A"]
        ]
    return QListH

#Return: none
#Parameters: user name
#Purpose: Game that asks the math questions based on difficultiy lever
def MathGame(pName = ""):
    #Declare and initialize variables
    category = questionAnswer = ""
    menuSelection = score = 0
    Easy = Moderate = Hard = []
    menuSelection = userGuess = points = userScore = 0

    #Display Title
    print(f"Hello {pName}".center(40) + "\n")
    print("Welcome to".center(40) + "\n")
    sleep(.5)
    print("Math".center(40) + "\n")
    sleep(.5)
    print("Jeopardy".center(40) + "\n")
    sleep(.5)

    while menuSelection != 3: 
        score = 0
        category = ""
        menuSelection = GameMenu()
                               
        if menuSelection == 1:
        #1 Display Rules
            print(f"\n{'*'*40}")
            print(f"Choose your category.".center(40)+ "\n")
            print(f"Answer the multiple choice questions.".center(40)+ "\n")
            print(f"Correct answers increase your score, wrong answers decreas it.".center(40)+ "\n")
            print(f"Play until you have answered all questions in all 3 levels".center(40)+ "\n")
            print(f"...or until you get bored.".center(40)+ "\n")
            print(f"\n{'*'*40}")
        elif menuSelection == 2:

            Easy = LoadEasy()
            Moderate = LoadModerate()
            Hard = LoadModerate()

            categoryList = []
            categoryList.append(["A","Easy for 100"])
            categoryList.append(["B","Moderate for 200"])
            categoryList.append(["C","Hard for 300"])
            categoryList.append(["X","I'm bored with math"])

            #Prompt for category and validate answer
            while category != "A" and category != "B" and category != "C" and category != "X" and len(categoryList) > 1 :
                #category list will still contain X when all others have been answered
                
                print("Available Categories".center(40))
                for cat in categoryList:
                    print(f"\n {cat[0]}) {cat[1]} ")

                category = input("\nPlease choose a category:  ").strip().upper()
  
                if category == "A" and len(Easy) > 0:
                    qList = Easy
                    points = 100
                elif category == "B" and len(Moderate) > 0:
                    qList = Moderate
                    points = 200
                elif category == "C" and len(Hard) > 0:
                    points = 300
                    qList = Hard
                elif category == "X":
                    #print(f"\nFinal scrore = {score}\n")
                    break
                else:
                    print(f"Sorry {pName} {category} is not valid. Please enter only A,B or C.\n")
                    category = ""
                    continue
                #print(categoryList)
                #if len(categoryList) == 0:
                    
                #show caption and answers
                while questionAnswer not in ["A","B","C","D"]:
                    QNo = randint(0,len(qList) -1)
                    ques = qList[QNo]
                    print(f"\nQuestion: {ques[0]}\nA) {ques[1][0]}\nB) {ques[1][1]}\nC) {ques[1][2]}\nD) {ques[1][3]}\n ")
                    #prompt player for answer and validate
                    questionAnswer = input("Please select your answer: ").strip().upper()
                    if questionAnswer not in ["A","B","C","D"]:
                        print(f"\n {questionAnswer} is not valid. Please enter A,B,C or D\n")
                        continue
                    elif questionAnswer == ques[2]:
                        #if player is correct add 10 points
                        print("\nThat answer is correct!")
                        score += points
                    else:
                    #if player is wrong subtract 5 points
                        print(f"\nThat answer is incorrect!")
                        score -= points
                        
                    qList.remove(ques)
                    if len(qList) == 0:
                        #if no more questions remove from categoryList
                        for i in range(len(categoryList) - 1, -1, -1):
                            if categoryList[i][0] == category:
                                del categoryList[i]
                       
                    print(f"Your scrore = {score}\n")

                category = ""
                questionAnswer = ""
             
            print(f"Your final sroce = {score}\n")

        else:
            #exit menu

 
            print("\nThank you for playing Math Jeopardy!\n")

   

#Return: none
#Parameters: none
#Purpose: Game that asks the user to guess a dice roll total
def GuessTheRoll():
    #Create constant to store 5 rounds
    ROUNDS = 5
    #Declare and initialize variables
    menuSelection = userGuess = diceSum = computerScore = diceOne = diceTwo = userScore = 0
    #Display Title
    print("\n\nWelcome to my guess the dice roll game\n\n")
    sleep(1)
    print("            GUESS\n")
    sleep(1)
    print("             THE\n")
    sleep(1)
    print("             SUM\n")
    sleep(1)

    #Display menu and prompt for choice
    while menuSelection != 3:
        menuSelection = GameMenu()
        userScore = 0
        computerScore = 0
        #If user picked 1 display rules
        if menuSelection == 1:
            print(f"\n{'*'*40}")
            print(f"You will try to guess what the sum of the 2 dice thrown will be.".center(40)+ "\n")
            print(f"If you guess correctly you earn a point.".center(40)+ "\n")
            print(f"If not the computer earns the point.".center(40)+ "\n")
            print("Highest score after 5 rounds wins".center(40)+ "\n")
            print(f"\n{'*'*40}")
        #if user picked 2 play game
        elif menuSelection == 2:
            #loop through game
            for i in range(ROUNDS):
                diceOne = 0
                diceTwo = 0
                diceSum = 0
                #display round
                print(f"\n{'*'*40}")
                print(f"Round {i+1}!".center(40)+ "")
                print(f"{'*'*40}\n")
                
                #prompt for guess of sum of 2 dice
                userGuess = 0
                while userGuess <2 or userGuess > 12:
                    try:
                        userGuess = int(input("Please guess the sum of the 2 dice (2-12): "))
                        if userGuess < 2 or userGuess >12:
                            print("\nYour guess must be between 2 and 12. Please try again")
                    except ValueError:
                        print("\nMust type a number\n")
                #roll/display dice
                sleep(1)
                print("\nHere comes the first roll...")
                sleep(.5)
                diceOne = RollDice()
                print("\nHere comes the second roll...")
                sleep(.5)
                diceTwo = RollDice()
                
                #sum dice
                diceSum = diceOne + diceTwo
                if diceSum == userGuess:
                    #if correct give point
                    print("Correct!")
                    userScore +=1
                else:
                    #if wrong computer gets point
                    print("Wrong")
                    computerScore += 1
                print(f"\nCurrent scrore: \nPlayer: {userScore}\nComputer Score {computerScore}\n\n")

            if computerScore > userScore:
                print(f"All {ROUNDS} are finsished. The computer has beaten you.\n")
            else:
                print("(All {ROUNDS} are finsished. The winner is YOU!\n")
           
        #if user picked 3 exit back to main menu
        else:
            print("Thank you for playing my Guess the Dice Game.")

#return: none
#Parameters: 1 String for name
#Purpose: this game lests the player draw a card and the computer - high card wins
def HighCardWins(pName= ""):
#Create cards
    ACE = "*- - -*\n| ♣   |\n|  A  |\n|   ♣ |\n*- - -*"
    KING = """*- - -*
 | ♣   |
 |  K  |
 |   ♣ |
 *- - -*"""
    QUEEN = """*- - -*
 | ♣   |
 |  Q  |
 |   ♣ |
 *- - -*"""
    JACK = """*- - -*
 | ♣   |
 |  J  |
 |   ♣ |
 *- - -*"""
    TEN = """*- - -*
 | ♣   |
 |  10 |
 |   ♣ |
 *- - -*"""
    NINE = """*- - -*
 | ♣   |
 |  9  |
 |   ♣ |
 *- - -*"""
    EIGHT = """*- - -*
 | ♣   |
 |  8  |
 |   ♣ |
 *- - -*"""
    SEVEN = """*- - -*
 | ♣   |
 |  7  |
 |   ♣ |
 *- - -*"""
    SIX = """*- - -*
 | ♣   |
 |  6  |
 |   ♣ |
 *- - -*"""
    FIVE = """*- - -*
 | ♣   |
 |  5  |
 |   ♣ |
 *- - -*"""
    FOUR = """*- - -*
 | ♣   |
 |  4  |
 |   ♣ |
 *- - -*"""
    THREE = """*- - -*
 | ♣   |
 |  3  |
 |   ♣ |
 *- - -*"""
    TWO = """*- - -*
 | ♣   |
 |  2  |
 |   ♣ |
 *- - -*"""
    #Create a list to store the cards
    cardList = [TWO,THREE,FOUR,FIVE,SIX,SEVEN,EIGHT,NINE,TEN,JACK,QUEEN,KING,ACE]
    #declar and initalize variables
    winner = ""
    menuSelection = playerCard = computerCard = playerScore = computerScore = turn = 0
    #Display Title
    print(f"\n\nWelcome {pName} to High Card Wins!\n\n")
    sleep(1)
    print("            High\n")
    sleep(1)
    print("            Card\n")
    sleep(1)
    print("            Wins\n")
    sleep(1)
    while menuSelection != 3:
        #Display Menu
        menuSelection = GameMenu()
        
        if menuSelection == 1:
        #1 Display Rules
            print(f"\n{'♣'*40}")
            print(f"{pName} draws a card.".center(40)+ "\n")
            print(f"Then the compute draws a card.".center(40)+ "\n")
            print("Highest gets a point".center(40)+ "\n")
            print("First one to 5 points wins".center(40)+ "")
            print(f"{'♣'*40}\n")
        elif menuSelection == 2:
            #play game
            #loop game until someone gets 5 points
            playerScore = computerScore = turn = 0
            while playerScore != 5 and computerScore != 5:
                turn += 1
                #Display round #
                print(f"\n{'♣'*40}")
                print(f"Round {turn}!".center(40))
                print(f"\n{'♣'*40}")
                input(f"\nOkay {pName}, Press enter to draw a card: ")
                sleep(.5)
                #generate and display a random card for player
                print("\nNow it's the computers turn..")
                playerCard = randint(2,14)
                print(f"\n{pName}'s card is \n {cardList[playerCard -2]}\n")
                sleep(.5)

                #generate and display random card for computer
                computerCard = randint(2,14)
                print(f"\nComputer's card is \n {cardList[computerCard -2]}\n")
                sleep(.5)
                #force tie to test code                
                #computerCard = 2
                #playerCard = 2
                #compare cards and give point to winner
                if playerCard > computerCard:
                    playerScore +=1
                    print(f"\n{pName} wins round {turn}!")
                elif computerCard > playerCard:
                    print(f"\nThe computer wins round {turn}!")
                    computerScore += 1
                else:
                    #tie nobody wins
                     print("\nIt's a tie. No winner for round {turn}!")
                print(f"\nScore at the end of round {turn}\n")
                print(f"{pName} - {playerScore}\n")
                print(f"Computer - {computerScore}\n")
                

            #display winner of the round
            print(f"Game over after {turn} rounds's!".center(40)+ "♣")
            
            if playerScore == 5:
                print("\n{pname} Wins!!")
            else:
                print("\nThe Computer Wins!")
                computerScore += 1


        #Display winner of game
        else:
            #exit menu
            print("Thank you for playing my High Card Wins Game.\n")
  
def TriviaGame(pName = ""):
    category = questionAnswer = ""
    menuSelection = score = 0
    
    Animals = [
        ["1. What animal runs the fastest",["Cheetah","Gazelle","Pronghorn","Zebra"],"A"],
        ["2. What animal is the tallest",["Elephant","Capybara","Giraffe","Mouse"],"C"],
        ["3. What animal is the strongest",["Meercat","Blind Shrew","Honey Badger","Gorilla"],"D"],
        ["4. What animal is the smallest",["Hyena","Mosqito","Koala","Cat"],"B"],
        ["5. What animal is the fattest",["Italian Greyhound","Hippopaotamus","Flamingo","Racoon"],"B"]
        ]

    Cars = [
        ["1. Which car currently holds the record for the fastest production car?", ["Bugatti Chiron", "SSC Tuatara", "Koenigsegg Jesko Absolut", "Hennessey Venom F2"], "C"],
        ["2. Which manufacturer produces the '911' model?", ["Ferrari", "Lamborghini", "Porsche", "Aston Martin"], "C"],
        ["3. What was the first mass-produced car in the world?", ["Ford Model T", "Volkswagen Beetle", "Oldsmobile Curved Dash", "Toyota Corolla"], "A"],
        ["4. In which country was the company BMW founded?", ["Italy", "USA", "France", "Germany"], "D"],
        ["5. What does the 'EV' in EV vehicles stand for?", ["Engine Variant", "Electric Vehicle", "Energy Value", "Electronic Valve"], "B"]
    ]

    People = [
        ["1. Who is the current CEO of Amazon?", ["Jeff Bezos", "Elon Musk", "Tim Cook", "Andy Jassy"], "D"],
        ["2. According to Forbes, who is often cited as the wealthiest actor/filmmaker?", ["Tom Cruise", "Tyler Perry", "Jerry Seinfeld", "George Clooney"], "B"],
        ["3. Who is the best Python Professor",["Xavier","Splinter","Plato","Cox"],"D"],
        ["4. Which historical figure is known for the theory of relativity?", ["Isaac Newton", "Albert Einstein", "Nikola Tesla", "Marie Curie"], "B"],
        ["5. Who was the first person to step on the moon?", ["Buzz Aldrin", "Yuri Gagarin", "Neil Armstrong", "Michael Collins"], "C"]
    ]


    #Display Title
    print("\n\nWelcome {pName} to Trivia!\n")
    while menuSelection != 3:
        score = 0
        category = ""
        menuSelection = GameMenu()
        if menuSelection == 1:
        #1 Display Rules
            print(f"\n{'*'*40}")
            print(f"Choose a categeory and answer trivia questions.".center(40)+ "\n")
            print(f"Correct answers add 10 points, wrong answers subtract 5 points".center(40)+ "\n")
            print(f"{'*'*40}\n")
        elif menuSelection == 2:
            #Prompt for category and validate answer
            while category != "A" and category != "B" and category != "C":
                category = input("\nPlease choose a category: \nA) Animals\nB) Cars\nC) People\n\nSelection: ").strip().upper()
                if category == "A":
                    qList = Animals
                elif category == "B":
                    qList = Cars
                elif category == "C":
                    qList = People
                else:
                    print(f"Sorry {pName} {category} is not valid. Please enter only A,B or C.\n")
                    continue
              
            #show question and answers
            for ques in qList:
                while questionAnswer not in ["A","B","C","D"]:
                    print(f"\nQuestion: {ques[0]}\nA) {ques[1][0]}\nB) {ques[1][1]}\nC) {ques[1][2]}\nD) {ques[1][3]}\n ")
                    #prompt player for answer and validate
                    questionAnswer = input("Please select your answer: ").strip().upper()

                    if questionAnswer not in ["A","B","C","D"]:
                        print(f"\n {questionAnswer} is not valid. Please enter A,B,C or D\n")
                        continue
                    elif questionAnswer == ques[2]:
                        #if player is correct add 10 points
                        print("\nThat answer is correct!")
                        score += 10
                    else:
                    #if player is wrong subtract 5 points
                        print(f"\nThat answer is incorrect!")
                        score -= 5
                    #Display running score
                    print(f"Current scrore = {score}")
                questionAnswer = ""
            #Show score of game
            if score > 30:
                print(f"\nGreat job {pName} - Final score: {score}/50\n")
            elif score > 40:
                print(f"\nGreat job {pName} - Final score: {score}/50\n")
            else:
                print(f"\nFinal score: {score}/50. You should probably stay home on Triva night at your local bar.\n")

        else:
            #exit menu
            print("Thank you for playing my Trivia Game.\n")
        
    

def main():
    #declare and init variables
    menuChoice = userName = ""
    #Display Title
    #Prompt for user name
    userName = input("\nPlease enter your name ")
    print(f"Hello {userName}!")
    sleep(.5)
    print("Choose a game to play form the menu below\n")
    #prompt user for mini game to play
    while menuChoice != "5":
        print("1) Guess the Roll\n2) High Card Wins\n3) Trivia Game \n4) Math Game \n5) Exit\n")
        menuChoice = input("Please select from the menu: ")
        if menuChoice == "1":
            #if 1 Dice game
            sleep(.5)
            GuessTheRoll()
        elif menuChoice == "2":
            #if 2 High card
            HighCardWins(userName)
        elif menuChoice == "3":
            #if 3 trivia game
            TriviaGame(userName)
        elif menuChoice == "4":
            #if 4 Math game
            MathGame(userName)
        elif menuChoice == "5":
            #if 5 End
            print(f"Thank you {userName} for playing my games")
        else:
            print(f"Sorry, {userName} {menuChoice} is an invalid choice, please try again.\n")



   
    
main()
