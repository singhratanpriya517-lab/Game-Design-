""" import random to choose computer its choice
 user input to choose his choice
 now we have 3 different cases
  cases :
  COMP   VS   USER
  ROCK  - ROCK  - TIE
        - PAPER - USER WINS
        - SCISSOR - COMP WINS
        
  PAPER - PAPER  - TIE    
         - ROCK  - COMP WINS
         - SCISSOR - USER WINS
        
  SCISSOR - SCISSOR - TIE
           - PAPER - COMP WINS
        -    ROCK - USER WINS     
         IF USER CHOICE == COMP CHOICE 
          TIE
           ELSE 
            IF COMP == ROCK
              IF USER == PAPER
                PRINT (" USER WINS")
              ELSE :
                PRINT ("COMP WINS")
            ELIF COMP == PAPER 
              IF USER == SCISSOR
                 PRINT ("USER WINS")
              ELSE :
                 PRINT ("COMP WINS)
             ELSE : COMP == SCISSOR
               IF USER == ROCK 
                  PRINT ("USER WINS")
                ELSE :
                  PRINT("COMP WINS)       
           """
import random

choices = ['Rock' ,'Paper ','Scissor']
userschoice =  input("Enter your choice(Rock ,Paper, Scissor):")
computerchoice = random.choice(choices)
print(f"userchoice is: {userschoice}")
print(f"computerchoice is :{computerchoice}")

if userschoice == computerchoice:
    print("IT IS A TIE")
else :
    if computerchoice == "Rock" :
        if userschoice == "Paper":
            print("User wins")
        else :
            print("Computer wins")
    elif computerchoice == "Paper":
        if userschoice == "Scissor":
            print("Users wins")
        else :
            print("Computer wins")
    elif computerchoice == "Scissor":
        if userschoice == "Rock":
            print("User wins")
        else :
            print("Computer wins")
            
