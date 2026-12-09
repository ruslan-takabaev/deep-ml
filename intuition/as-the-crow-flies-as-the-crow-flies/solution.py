from math import sqrt

def distance(a, b):
    c = []
    for i in range(0, len(a)):
        c.append(b[i]-a[i])

    temp_squares = 0
    for j in range(0, len(c)):
        temp_squares += c[j]**2

    return sqrt(temp_squares)
    
