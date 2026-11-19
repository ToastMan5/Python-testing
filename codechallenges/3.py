dig1,dig2,dig3,dig4 = input("Enter 1st digit: "), input("Enter 2nd digit: "), input("Enter 3rd digit: "), input("Enter 4th digit: ")
digits = dig1+dig2+dig3+dig4
print(f"Digits = {digits}")

possibilities = []
solutions = []

possible = ""

for i in range(4):
    for j in range(4):
        for k in range(4):
            for l in range(4):
                possible += digits[i] + digits[j] + digits[k] + digits[l]
                possibilities.append(possible)
                possible = ""

for x in possibilities:
    if x not in solutions: solutions.append(x)

for element in solutions: print(element)

