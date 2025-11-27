# Millionaire Game
questions=[["Who is heart of Shree Krishn","Shri Vrinda Ji","Shree Meera Ji","Shree Rukmini Ji","Shree Radha Rani",4],
           ["Who is best friend of Shree Krishn","Shri Lalita Ji","Shree Sudama Ji","Shree Udhav Ji","Shree Arjun Ji",2],
           ["Shree Krishn Favourite Leela","Gaiya Charana","Makhan Churana","Maha Raas","Maiya Ko Paresaan Karna",1234],
           ["Shree Krishn favourite food","Makhan","Mishri","Chori ka Makhan","Kishori ji Adhramrat",4]]


prizes=[10000,32000,40000,45000,50000,100000,1500000,3000000]
i=0
for question in questions:
    sum=0
    print(question[0])
    print(f"a. {question[1]}\nb. {question[2]}\nc. {question[3]}\nd. {question[4]}")
    # Check whether the answer is correct or not
    answer=int(input("Enter your answer (1-4): "))
    if(question[5]==answer):
        print("Correct Answer")
    else:
        print(f"Incorrect answer, The correct answer is {question[5]}")
        print("Better Luck Next Time")
        break
    # sum+=prizes[i]
    print(f"You won {prizes[i]}")
    i+=1
