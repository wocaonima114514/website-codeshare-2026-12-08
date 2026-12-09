'''
Optimal change (money) calculator
'''
def getValidInput():
    while(True):
        try:
            user = float(input("Enter a Money Value"))
        except ValueError:
            print("Not allow to enter letters")
            continue
        break
    return user


user = getValidInput()

money_values =[100,50,20,10,5,2,1,0.25,0.1,0.01]#North America
for i in money_values:
    counter = user//i
    user -= counter*i
    print(counter)
