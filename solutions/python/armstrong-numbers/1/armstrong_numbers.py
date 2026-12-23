def is_armstrong_number(number):
    myNum = str(number)
    result = 0
    for numbers in range(0, len(myNum)):
        result += int(myNum[numbers]) ** len(myNum)

    if result == int(number):
        return True 
    else:
        return False
