import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

#Write your code below this line 👇

user = input("choose: ")
r_p_s = ["rock", "paper", "scissors"]
random_num = random.randint(0,2)
machine_turn = r_p_s[random_num]
print(machine_turn)
if user == machine_turn:
    print("it is a draw")
elif user != machine_turn:
    if user == "rock" and machine_turn == "scissors":
        print(f"you Won"+ rock)
    elif user == "paper" and machine_turn == "rock":
        print("you Won "+ paper)
    elif user == "scissors" and machine_turn == "paper":
        print("you Won "+ scissors)
else:
    print("you lost")


