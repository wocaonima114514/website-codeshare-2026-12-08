from random import randint
import sys

try:
    COLOUR = sys.stdout.shell
except AttributeError:
    raise RuntimeError("Use IDLE")

COL_LIB = {"X":"hit", #not in word
          "N":"SYNC", #not yet guessed
          "V":"KEYWORD", #orange: appears but not correct place
          "O":"STRING" #green: correct place and letter
          }
#this code copied from Wordle

SRC = 'have emerged through traditional brainstorming methods alone random word generators have practical applications'.upper().split(' ')
target = SRC[randint(0,len(SRC)-1)].upper()
chance = 9
tried = 0
guessed_letter = []
guess_clue = ['_'] * len(target)
color_clue = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
print(target)

def getColorClue():
    OXV = ['N']*26
    for i in guessed_letter:
        if i in target:
            idx = color_clue.index(i)
            OXV[idx] = 'O'
        elif i not in target:
            idx = color_clue.index(i)
            OXV[idx] = 'V'
    return OXV

def colorClue(word, clues):
    for i,c in enumerate(clues):
        COLOUR.write(word[i],COL_LIB[c])
    return

def gameDisp():
    print('\n'*5)
    colorClue(color_clue, getColorClue())
    print('\n'*2)
    print('you have',chance - tried,'chances left')
    print()
    print()
    if(tried==0):
        print()
        print()
        print()
        print()
        print()
        print()
    if(tried==1):
        print()
        print()
        print()
        print()
        print()
        print("_K_____")
    if(tried==2):
        print()
        print(" |     ")
        print(" |     ")
        print(" |     ")
        print(" |     ")
        print("_K_____")
    if(tried==3):
        print(" ____  ")
        print(" |   | ")
        print(" |     ")
        print(" |     ")
        print(" |     ")
        print("_K_____")
    if(tried==4):
        print(" ____  ")
        print(" |   | ")
        print(" |   O ")
        print(" |     ")
        print(" |     ")
        print("_K_____")
    if(tried==5):
        print(" ____  ")
        print(" |   | ")
        print(" |   O ")
        print(" |   | ")
        print(" |     ")
        print("_K_____")
    if(tried==6):
        print(" ____  ")
        print(" |   | ")
        print(" |  \\O ")
        print(" |   | ")
        print(" |     ")
        print("_K_____")
    if(tried==7):
        print(" ____  ")
        print(" |   | ")
        print(" |  \\O/")
        print(" |   | ")
        print(" |     ")
        print("_K_____")
    if(tried==8):
        print(" ____  ")
        print(" |   | ")
        print(" |  \\O/")
        print(" |   | ")
        print(" |  /  ")
        print("_K_____")
    if(tried==9):
        print(" ____  ")
        print(" |   | ")
        print(" |  \\O/")
        print(" |   | ")
        print(" |  / \\")
        print("_K_____")
    print('\n' *5)
    print(*guess_clue)
    print('\n' *5)

def getValidInput():
    while(True):
        gameDisp()
        user = input('enter a letter to try: ').upper()
        if len(user) != 1:
            print('please enter 1 letter')
        elif user > 'Z' or user < 'A':
            print('please enter between A~Z')
        else:
            return user

def gameLogic(guess, target):
    listed_target = list(target)
    for i in range(len(listed_target)):
        if listed_target[i] == guess:
            guess_clue[i] = guess
    return guess_clue                    
        
while chance - tried != 0:
    guess = getValidInput()
    gameLogic(guess, target)                   
    if guess in guessed_letter:
        print('don\'t guess the same letter')
        continue
    if guess not in target:
        tried += 1
    if '_' not in guess_clue:
        gameDisp()
        print('you win')
        break
    if chance - tried == 0:
        gameDisp()
        print('you lose')
        break
    guessed_letter.append(guess)
