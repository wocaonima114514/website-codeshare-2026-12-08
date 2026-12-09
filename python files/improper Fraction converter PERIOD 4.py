'''
improper fraction and mix fraction converter
'''

valid_input = list("1234567890 /")
mix = False
improper = False
print("use space to seperate the whole number part and fraction part of the mix fraction")
print("use / to represent divide")
def getValidInput():
    global mix, improper
    while(True):
        slash = 0
        space = 0
        valid = True
#        print("use space to seperate the whole number part and fraction part of the mix fraction")
#        print("use / to represent divide")
        user = input("please enter a fraction: ")
        for i in user:            
            if i == " ":
                space +=1
            elif i == "/":
                slash +=1
            if slash >1 or space >1:
                print("Not allow to enter more than 1 dividing symbol or spaces")
                valid = False #如果循环嵌套，break 和 continue 默认只影响它们所在的那一层循环
                break
            if i not in valid_input:
                print("your enter is not valid")
                valid = False
                break
            
        if not valid:
            continue
        if " " in user: ## if space is in user, which means user is a mix fraction
            user = user.split(" ")
            fraction_part = user[1]
            temp = fraction_part.split("/")
            for i in range(len(temp)):
                temp[i] = int(temp[i])
            if temp[1] == 0:
                print("the denominator cannot be zero")
                print("try again")
                continue
            mix = True
        else:
            temp = user.split("/") #check if the numerator is smaller than denominator
            for i in range(len(temp)):
                temp[i] = int(temp[i])
            if temp[0] <= temp[1]:
                print("the numerator must be greater than denominator")
                continue
            if temp[1] == 0:
                print("the denominator cannot be zero")
                print("try again")
                continue
            improper = True
        break
    return user

def converter(mode,user):
    if mode == 1: # mode 1 is improper into mix fraction
        formula = user.split("/")
        for i in range(len(formula)):
            formula[i] = int(formula[i])
        whole_number = formula[0] // formula[1]
        top_number = formula[0] % formula[1]
        bottom_number = formula[1]
        answer = f"{whole_number} {top_number}/{bottom_number}"
        print("the fraction you entered was an improper fraction")
        print(f"it would be {answer} if convert it into mix fraction")
    elif mode == 2: # mode 2 is mix fraction onto improper fraction
        fraction_part = user[1]
        whole_number = int(user[0])
        formula = fraction_part.split("/")
        print(formula)
        for i in range(len(formula)):
            formula[i] = int(formula[i])
        top_number = whole_number * formula[1]
        bottom_number = formula[1]
        answer = f"{top_number}/{bottom_number}"
        print("the fraction you entered was an mix fraction")
        print(f"it would be {answer} if convert it into improper fraction")
    return

user =getValidInput()
if(mix):
    converter(2,user)
else:
    converter(1,user)

