import math
def solve(coef1: int, power1: int, coef2: int, power2: int, coef3: int, power3: int):
    positiveIntervals = []
    negativeIntervals = []
    # First Derivative done
    newCoef1 = coef1 * power1
    newPower1 = power1 - 1 
    newCoef2 = coef2 * power2
    newPower2 = power2 - 1 
    newCoef3 = coef3 * power3
    newPower3 = power3 - 1
    print("{}x^{} {}x^{} {}x^{}".format(newCoef1, newPower1, newCoef2, newPower2, newCoef3, newPower3))
    # Solve quadratic now, -b +- sqrt(b^2 - 4ac) / 2a
    quadPositive = (-newCoef2 + math.sqrt(pow(newCoef2, 2)-4*newCoef1*newCoef3))/(2*newCoef1)
    quadNegative = (-newCoef2 - math.sqrt(pow(newCoef2, 2)-4*newCoef1*newCoef3))/(2*newCoef1)
    print("{} and {}".format(quadPositive, quadNegative))
    # Figure out the testValues being used
    minimum = min(quadPositive, quadNegative)
    maximum = max(quadPositive, quadNegative)
    testValue1 = minimum-1
    testValue2 = (minimum + maximum) / 2
    testValue4 = maximum+1
    print("{}, {}, {}".format(testValue1, testValue2, testValue4))
    # Substitute in values and recieve values
    test1 = newCoef1*pow(testValue1, newPower1) + newCoef2*pow(testValue1, newPower2) + newCoef3*pow(testValue1, newPower3)
    test2 = newCoef1*pow(testValue2, newPower1) + newCoef2*pow(testValue2, newPower2) + newCoef3*pow(testValue2, newPower3)
    test4 = newCoef1*pow(testValue4, newPower1) + newCoef2*pow(testValue4, newPower2) + newCoef3*pow(testValue4, newPower3)
    print("{} {} {} ".format(test1, test2, test4))
    # Determine the intervals
    if test1 > 0:
        positiveIntervals.append("(-inf, {})".format(minimum))
    else:
        negativeIntervals.append("(-inf, {})".format(minimum))
    if test2 > 0:
        positiveIntervals.append("({},{})".format(minimum, maximum))
    else:
        negativeIntervals.append("({},{})".format(minimum, maximum))
    if test4 > 0:
        positiveIntervals.append("({}, inf)".format(maximum))
    else:
        negativeIntervals.append("({}, inf)".format(maximum))
    print("Positive Intervals: {}".format(positiveIntervals))
    print("Negative Intervals: {}".format(negativeIntervals))

print(solve(coef1=1,  power1=2, coef2=0, power2=0, coef3=0, power3=0))
