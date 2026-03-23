print("Welcome to my computer quiz!")

playing = input("Do you want to play? ")

if playing.lower() != "yes":
    quit()

print("Okay! let's play:)")
score = 0

answer = input("What does CPU stands for? ")
if answer == "central processing unit":
    print("Correct!")
    score +=1
else:
    print("Incorrect!")

answer = input("What does GPU stands for? ")
if answer == "graphic processing unit":
    print("Correct!")
    score +=1
else:
    print("Incorrect!")

answer = input("what does RAM stands for? ")
if answer == "random acess memory":
    print("Correct!")
    score +=1
else:
    print("Incorrect!")

print("You got "+ str(score) + " questions correct!")

