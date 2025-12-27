import random
board=[[0,0,0],[0,0,0],[0,0,0]]

for i in range(len(board)):
    print(board[i])


def check():
    for i in range(len(board)):
        if board[i].count('x')==3 or board[i].count('o')==3:
            return True
        if(board[0][i]==board[1][i] and board[0][i]==board[2][i] and board[0][i]!=0):
            return True
    
def comp():
    comp_i=random.randint(0,2)
    comp_j=random.randint(0,2)
    return comp_i,comp_j

while(True):    
    i=int(input("Please enter row :"))
    j=int(input("Please enter col :"))

    board[i-1][j-1]='x'

    for i in range(len(board)):
        print(board[i])
    if(check()):
        print("You have won the match bro!!!")  
        break
    print("users time ")
    while(True):
        comp_i,comp_j=comp()
        if(board[comp_i-1][comp_j-1]==0):
            board[comp_i-1][comp_j-1]='o'
            break
   
    for i in range(len(board)):
        print(board[i])
    if(check()):
        print("You have lost the match bro!!!")
        break




