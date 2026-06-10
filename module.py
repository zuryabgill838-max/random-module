import random
choose =random.randint(20,30)
count= 0
while True:
    myguess=int(input("Guess a num btw 20 to 30:"))
    count +=1
    if count>4:
     print("Sorry, you've used all your guesses. The number was", choose)
     break
     if myguess==choose:
         print("Congratulation you pass the num.")
         print(f"It took you {count} guesses.")
         break
     else:
          print("Sorry, that's not the number I was thinking of.")
import random

userlist = ["amna", "Farah", "sana", "fatima", "ali", "umer"]

index = random.randint(0, 5)
print(userlist[index])   
balance=80000
amount=int(input("enter amount "))
if amount<=0:
        print("invalid")
elif amount> 80000:
        print("insufficent")
else:
        balance=balance-amount
        print("successfull transaction")
        print("remaining balance:",balance)
import random

choice=["lion","wolf","tiger"]
while True:
    random_choice=random.choice(choice)
    user_choice =input("Enter lion,tiger, or wolf ").lower()
    if user_choice == random_choice:
        print("It's a tie!")
    elif user_choice == "lion" and random_choice == "wolf":
        print("You win! lion beats wolf.")
    elif user_choice == "wolf" and random_choice == "tiger":
        print("You win! wolf beats tiger.")
    elif user_choice == "tiger" and random_choice == "lion":
        print("You win! tiger beats lion.")
    else:
        print(f"You lose! {random_choice.capitalize()} beats {user_choice}.")
    
        
