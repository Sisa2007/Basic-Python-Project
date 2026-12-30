questions = [
["What is the capital of France ?", "Berlin", "Paris", "Rome", "Chennai", 2],
["Which planet is known as the Red Planet?", "Earth", "Mars", "Jupiter", "Venus", 2],
["Who wrote 'Romeo and Juliet'?", "William Shakespeare", "Charles Dickens", "Mark Twain", "Jane","Austen", 1],
["What is the largest ocean on Earth?", "Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic","Ocean", 3],
["Which gas do plants absorb from the atmosphere?", "Oxygen", "Nitrogen", "Carbon Dioxide","Hydrogen", 3],
["Who painted the Mona Lisa?", "Vincent van Gogh", "Pablo Picasso", "Leonardo da Vinci","Michelangelo", 3],
["What is the hardest natural substance on Earth?", "Iron", "Diamond", "Gold", "Quartz", 2],
["Which country hosted the 2016 Summer Olympics?", "China", "Brazil", "UK", "Japan", 2],
["What is the smallest prime number?", "0", "1", "2", "3", 3]]

for question in questions:
    print(question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")
    ans=int(input("Enter the answer.1 for a,2 for b,3 for c,4 for d : "))
    if(question[5]==ans):
        print("Correct answer")
    else:
        print(f"Wrong answer . correct answers is {question[5]}")
        print("Better luck next time")
        break