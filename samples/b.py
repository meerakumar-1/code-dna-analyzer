def addEvenNumbers(numbersList):
    sumOfEvenNumbers = 0

    for indexCounter in range(len(numbersList)):
        currentNumber = numbersList[indexCounter]

        if currentNumber % 2 == 0:
            sumOfEvenNumbers = sumOfEvenNumbers + currentNumber

    return sumOfEvenNumbers
