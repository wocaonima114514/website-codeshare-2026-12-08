##
##                   _ooOoo_
##                  o8888888o
##                  88" . "88
##                  (| -_- |)
##                  O\  =  /O
##               ____/`---'\____
##             .'  \\|     |//  `.
##            /  \\|||  :  |||//  \
##           /  _||||| -:- |||||-  \
##           |   | \\\  -  /// |   |
##           | \_|  ''\---/''  |   |
##           \  .-\__  `-`  ___/-. /
##         ___`. .'  /--.--\  `. . __
##      ."" '<  `.___\_<|>_/___.'  >'"".
##     | | :  `- \`.;`\ _ /`;.`/ - ` : | |
##     \  \ `-.   \_ __\ /__ _/   .-` /  /
##======`-.____`-.___\_____/___.-`____.-'======
##                   `=---='
##^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
##            佛祖保佑       永无BUG
##

import sys
try:
    COLOUR = sys.stdout.shell
except AttributeError:
    raise RuntimeError("Use IDLE")

gridLength = 19
Xwin = False
Owin = False
winCondition = 5 # How many pieces in a role to get win
turn = gridLength**2

placed = [] # the list to store coordnates that already have a piece there

disp_game = [""]*(gridLength**2) #game board that would be display, Not the actual game list

game = []*(gridLength**2) #Actual game
for i in range(gridLength**2):
    game.append(i)  #create a list of number of 0~360
    
col_list =list("ABCDEFGHIJKLMNOPQRS") #to repercent X axis, also thses are the valid letters

turn_color_refer ={"X":"COMMENT", #colors of pieces
                   "O":"STRING"}
    
row_refer_dic = {"A":0, #each alphabet represent a number
                 "B":1,
                 "C":2,
                 "D":3,
                 "E":4,
                 "F":5,
                 "G":6,
                 "H":7,
                 "I":8,
                 "J":9,
                 "K":10,
                 "L":11,
                 "M":12,
                 "N":13,
                 "O":14,
                 "P":15,
                 "Q":16,
                 "R":17,
                 "S":18}

def getValidInput(placed):
    while(True):
        user = input("Enter a coord: ").strip().upper() # valid enter should look like this: A13, B4, S15...
        if user in placed:
            print("already placed a piece there!")
            continue
        if len(user) <2 or len(user) >3:
            print("Not a valid length")
            continue
        if user[0] not in col_list:
            print("Not a valid letter")
            print("please try again")
            continue        
        row = user[1:] #take the number part of user's input
        try:
             number = int(row)
        except:
            print("not a valid number")
            continue
        if number<1 or number>19:
            print("number is too big")
            continue
        placed.append(user)
        coord = [None,None]
        print(coord)
        coord[0] = row_refer_dic[user[0]] #convert the alphabet part into number, using the dic
        coord[1] = number -1
        print(coord)
        break
    return coord  #coord should be a list like [5,5]

def coordConverter(user): #convert to user's input into actual coordnate behind the screen
    spot = 0
    for i in range(user[0]):
        spot += 1
    for i in range(user[1]):
        spot += gridLength
    return spot

def gameDisp(board):
    print()
    print()
    print("    ",end="")
    for i in range(len(col_list)):
        print(f" {col_list[i]}  ",end="")
    print()
    print()
    for i in range(len(board)):
        if(i%gridLength == 0):
            row_num = i//gridLength+1
            if row_num <10:
                print(row_num,end="   ")
            elif row_num >=10:
                print(row_num,end="  ")
        if(board[i] == ""):
            print("   ",end="")
        else:
            print(" ",end="")
            COLOUR.write(board[i],turn_color_refer[board[i]])
            print(" ",end="")
        if(i%gridLength<gridLength -1):
            print("",end="|")
        elif(i<len(board)-1):
            print("\n    ---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---")
        else:
            print()
    print()
    print()
        
def checkWin(start,end,mode):
    global Xwin, Owin
    if mode == 1:   #mode 1 is leftUp to rightDown
        step = gridLength +1
    elif mode == 2: #mode 2 is rightUp to leftDown
        step = gridLength -1
    elif mode == 3: #mode 3 is top to bottom
        step = gridLength
    elif mode == 4: #mode 4 is left to right
        step = 1
    pointer = start
    Xcount = 0
    Ocount = 0
    while pointer <= end:
        #print(Owin,Xwin)
        if game[pointer] == "X":
            Xcount += 1
            Ocount = 0
        elif game[pointer] == "O":
            Ocount += 1
            Xcount = 0
        else:
            Xcount = 0
            Ocount = 0
        if Xcount == winCondition:
            Xwin = True
        elif Ocount == winCondition:
            Owin = True
        pointer +=(step)

def getCoordnateAndCheckWin(player):
#1
    spot = player
    while True:
        row = spot // gridLength
        col = spot % gridLength
        if row == 0 or col == 0: 
            break
        spot -= gridLength +1
    leftUp = spot

    spot = player
    while True:
        row = spot // gridLength
        col = spot % gridLength
        if row == gridLength-1 or col == gridLength-1:
            break
        spot += gridLength +1
    rightDown = spot
    checkWin(leftUp,rightDown,1)#First checkWin, from leftUp to rightDown


#2  
    spot = player
    while True:
        row = spot // gridLength
        col = spot % gridLength
        if row == 0 or col == gridLength-1: 
            break
        spot -= gridLength -1
    rightUp =spot
    
    spot = player
    while True:
        row = spot // gridLength
        col = spot % gridLength
        if row == gridLength-1 or col == 0:
            break
        spot += gridLength -1
    leftDown =spot
    checkWin(rightUp,leftDown,2)#Second checkWin, from rightUp to leftDown

#3
    spot = player
    while True:
        row = spot // gridLength
        col = spot % gridLength
        if row == 0:
            break
        spot -= gridLength
    top = spot
    
    spot = player
    while True:
        row = spot // gridLength
        col = spot % gridLength
        if row == gridLength-1:
            break
        spot += gridLength
    bottom = spot
    checkWin(top,bottom,3)#Third checkWin, from top to bottom
    
#4
    spot = player
    while True:
        row = spot // gridLength
        col = spot % gridLength
        if col == 0:
            break
        spot -= 1
    left = spot
    
    spot = player
    while True:
        row = spot // gridLength
        col = spot % gridLength
        if col == gridLength-1:
            break
        spot += 1
    right = spot
    checkWin(left,right,4)#Fourth checkWin, from left to right

while(True):
    gameDisp(disp_game)
    XorO = None
    if turn %2 ==0:
        XorO = 'O'
    else:
       XorO = 'X'
            
        #check if anyone win
    if Xwin == True:
        COLOUR.write("X player win","COMMENT")
        break
    elif Owin == True:
        COLOUR.write("O player win","STRING")
        break
    if turn == 0:
        print("it's a tie")
        break
    user = coordConverter(getValidInput(placed))
    game[user] = XorO
    disp_game[user] = XorO
    getCoordnateAndCheckWin(user)
    turn -= 1

