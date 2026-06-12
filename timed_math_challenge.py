import random
import time

OPERATORS=["+", "-", "*"]
MIN_NUMBER=11
MAX_NUMBER=30
TOTAL_QN=10

#creating the question
def generate_qn():
    left=random.randint(MIN_NUMBER, MAX_NUMBER)
    right=random.randint(MIN_NUMBER, MAX_NUMBER)
    operator=random.choice(OPERATORS)

    expr=f"{left} {operator} {right}"
    answer=eval(expr)
    return answer, expr

wrong=0
start=input("Press enter to start.")
start_time=time.time()

print("----------------------------")

#answering the question
for i in range(TOTAL_QN):
    answer, expr=generate_qn()
    while True:
        guess=input(f"#Problem {expr} = ")
        if guess==str(answer):
            break
        else:
            wrong+=1
            print("Wrong!")
            continue
end_time=time.time()
time_taken=end_time-start_time
correct=TOTAL_QN-wrong

print("----------------------------")

print(f"You have completed in {round(time_taken, 2)} seconds!")
print(f"correct: {correct}, incorrect: {wrong}")
print(f"Percentage: {round((correct/TOTAL_QN)*100, 2)}")
print("Good job!")
