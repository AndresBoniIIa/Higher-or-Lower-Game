# higher or Lower game  
# Andres Bonilla (Uconn Freshmen)

import random

#Setting original variables 
ran_num = random.randint(1,10)
user_guess = int(input("Please guess a number from 1-10: "))


#Checks wether the number is lower, higher, or equal to the ran_num
while(user_guess != ran_num):

    if (ran_num > user_guess):
        print("Number is too high!")
    
    elif (ran_num < user_guess):
        print("Number is too low!")
    
    user_guess = int(input("Try again: "))
    
else:
    print("Thats right!") 



