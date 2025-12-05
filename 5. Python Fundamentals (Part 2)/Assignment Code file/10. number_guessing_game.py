'''
Q10. Letʼs create a “Number Guessing Game”. Given a secret number (already decided by you), write a program that asks the user to guess it and prints:
•	if the guess is above the number
•	if the guess is below
•	if the guess matches
'''
ans_n = 60
while(True):
    n = int(input("guess the number: "))
    if n > ans_n: 
        print("your number is greatest.")
        # continue
    elif n < ans_n:
        print("your number is smallest.")
    elif n==ans_n:
        print("your guess is match. Congratulation! ")
        break
