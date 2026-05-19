board = [['*','*','*'],['*','*','*'],['*','*','*']]
x_turn = True
def printBoard():
    for i in range(3):
        print(board[i])
def checkGameState(board):
    for i in range(3):
        if(board[i].count('x') == 3):
            return 1
        elif(board[i].count('o') == 3):
            return -1
    for i in range(3): 
        if (board[0][i] == board[1][i] == board[2][i] and board[0][i] == 'x'):
            return 1
        elif(board[0][i] == board[1][i] == board[2][i] and board[0][i] == 'o'):
            return -1
    if (board[0][0] == board[1][1] == board[2][2] and board[0][0] == 'x'):
        return 1
    elif (board[0][0] == board[1][1] == board[2][2] and board[0][0] == 'o'):
        return -1
    if (board[2][0] == board[1][1] == board[0][2] and board[2][0] == 'x'):
        return 1
    elif (board[2][0] == board[1][1] == board[0][2] and board[2][0] == 'o'):
        return -1
    
    if(board[0].count('*') == 0 and board[1].count('*') == 0 and board[2].count('*') == 0):
        return 0
def minimax(state,isMax):
    if(checkGameState(state) != None):
        return checkGameState(state)
    
    if(isMax):
        best = -1000

        for i in range(3):
            for j in range(3):
                if(state[i][j] == '*'):
                    state[i][j] = 'x'

                    best = max(best, minimax(state,not isMax))

                    state[i][j] = '*'
        return best
    else:
        best = 1000

        for i in range(3):
            for j in range(3):
                if(state[i][j] == '*'):
                    state[i][j] = 'o'

                    best = min(best,minimax(state,not isMax))

                    state[i][j] = '*'
        return best
    
def findBestMove(state):
    bestVal = 1000
    bestMove = (-1,-1)

    for i in range(3):
        for j in range(3):
            if(state[i][j] == '*'):
                state[i][j] = 'o'

                moveVal = minimax(state,True)
                state[i][j] = '*'

                if(moveVal < bestVal):
                    bestMove = (i,j)
                    bestVal = moveVal
    if(bestVal == 1):
        print("Player Will Win")
    elif(bestVal == 0):
        print("It Will Be A Draw")
    else:
        print("AI Will Win")
    return bestMove
    
while True:
    printBoard()
    if(checkGameState(board) == 1):
        print("Player Wins")
        break
    elif(checkGameState(board) == -1):
        print("AI Wins")
        break
    elif(checkGameState(board) == 0):
        print("Draw")
        break
    if(x_turn):
        i,j = map(int,input().split())
        if(i == 9):
            break
        board[i][j] = 'x'
        x_turn = not x_turn
    else:
        i,j = findBestMove(board)
        board[i][j] = 'o'
        x_turn = not x_turn






    