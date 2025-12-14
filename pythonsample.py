def getinput():
    havenumber = False
    while not havenumber:
        number = input("\nEnter a number: ")
        try:
            number = int(number)
            havenumber = True
        except:
            print("enter a valid input")
    return number
def collatzconjecture():    
    number = getinput()
    count = 0
    while number != 1:
        print(number)
        if number % 2 == 0:
            number = number // 2
        else:
            number = number * 3 + 1
        count += 1
    print("Total steps:", count)

rerun = 'y'
collatzconjecture()
while rerun := input("rerun? (y/n) ").lower() != "n":
    collatzconjecture()


