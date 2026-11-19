def nah(a):
    if a < 50:
        a += 1
        return nah(a)
    return a
def factorial(a):
    if a == 0 or a == 1:
        return 1
    else: return a * factorial(a-1)


eh = int(input("Enter num: "))
print(nah(eh))
eh = int(input("Enter num: "))
print(factorial(eh))

