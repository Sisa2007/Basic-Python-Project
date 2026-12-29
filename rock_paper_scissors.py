import random
options=["rock","paper","scissors"]
player=input("Enter you choice(rock,paper,scissors) : ")
Ai=random.choice(options)
print(f"Your chose : {player}")
print(f"Computer chose : {Ai}")
if player==Ai:
    print("TIE MATCH")
elif player=='rock' and Ai=='scissors':
    print("player win")
elif player=='rock' and Ai=='Paper':
    print("Ai win")

elif player=='paper' and Ai=='scissors':
    print("Ai win")
elif player=='paper' and Ai=='rock':
    print("player win")
    
elif player=='scissors' and Ai=='paper':
    print("player win")
else:
    print("Ai win")
