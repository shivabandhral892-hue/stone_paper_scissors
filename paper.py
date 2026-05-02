'''
1 for stone

-1 for paper

0 for scissor

'''

computer = 1
youstr = input("Enter your choice:")

youDict = {"p": -1}
reverseDict = { 1:"stone"}

you = youDict[youstr]

print(f"computer chose {reverseDict[computer]}" )


if (computer== -1 and you == -1):
    print("You win!")

elif (computer== -1 and you == 0):
    print("You lose!")

elif (computer== -1 and you == 1):
    print("You win!")

elif (computer== 1 and you == 0):
    print("You win!")

elif (computer== 0 and you == -1):
    print("You win!")

elif (computer== 0 and you == 1):
   print("You lose!")

else:
   print("Something went wrong")