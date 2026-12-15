low, high = 1, 100
attempts = 0
print('Think of a number between 1 and 100')

while low <= high:
    guess = (low + high) // 2
    attempts += 1
    print('My guess:', guess)
    feedback = input('H=High L=Low C=Correct: ').upper()
    if feedback == 'C':
        print('Found:', guess, 'Attempts:', attempts)
        break
    elif feedback == 'H':
        high = guess - 1
    elif feedback == 'L':
        low = guess + 1
    else:
        print('Invalid input')
        attempts -= 1
else:
    print('Inconsistent feedback')
