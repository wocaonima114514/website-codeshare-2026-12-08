'''
                   _ooOoo_
                  o8888888o
                  88" . "88
                  (| -_- |)
                  O\  =  /O
               ____/`---'\____
             .'  \\|     |//  `.
            /  \\|||  :  |||//  \
           /  _||||| -:- |||||-  \
           |   | \\\  -  /// |   |
           | \_|  ''\---/''  |   |
           \  .-\__  `-`  ___/-. /
         ___`. .'  /--.--\  `. . __
      ."" '<  `.___\_<|>_/___.'  >'"".
     | | :  `- \`.;`\ _ /`;.`/ - ` : | |
     \  \ `-.   \_ __\ /__ _/   .-` /  /
======`-.____`-.___\_____/___.-`____.-'======
                   `=---='
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            佛祖保佑       永无BUG
            
'''

game = [0,1,2,3,4,5,6,7,8]
turn = 9
gridLength = 3
Xwin = False
Owin = False
winCondition = 3
def getValidInput():
    userX = None
    while True:
        try:
            userX = int(input("input 0~8:"))
        except ValueError:
            print("try again")
            continue
        
        if(userX not in game):
            print("not valid input")
            continue

        break
    return userX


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

def getCoordnate(player):
#111111111111111111111111111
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
    checkWin(leftUp,rightDown,1)#checkWin

#2222222222222222222222222222    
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
    checkWin(rightUp,leftDown,2)#checkWin

#33333333333333333333333333333333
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
    checkWin(top,bottom,3)#checkWin
    
#4444444444444444444444444444444444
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
    checkWin(left,right,4)
#Body of Game
while True:
    displayDisp = f'''
 {game[0]} | {game[1]} | {game[2]}
---+---+---
 {game[3]} | {game[4]} | {game[5]}
---+---+---
 {game[6]} | {game[7]} | {game[8]}
 '''
    XorO = None
    if turn %2 ==0:
        XorO = 'O'
    else:
        XorO = 'X'
        
    print(displayDisp)
    #check if anyone win
    if Xwin == True:
        print("X player win")
        break
    elif Owin == True:
        print("O player win")
        break
    if turn == 0:
        print("it's a tie")
        break
    player=getValidInput()
    game[player] = XorO
    getCoordnate(player)#checkWin function to calculate winning this line
    turn -= 1
    print(turn)
