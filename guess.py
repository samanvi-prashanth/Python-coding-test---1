import random
computer = random.randint(1,50)
attempts = 5
while attempts>0:
    user= int(input("Enter your guess : "))
    attempts-=1
    if user == computer:
        print("You got it right!")
        break
    else:
        if user<computer:
            print("Hint : The number entered is too low !🥶")
        else:
            print("Hint : The number entered is too high!🥵")
        for i in range(attempts):
            print("❤️",end= " ")
if attempts ==0 and user!=computer : 
    print("GAME OVER !")
    print("The correct number was",computer)