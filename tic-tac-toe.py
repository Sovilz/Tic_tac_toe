
def create_grid():
    line1 = [' ', ' ', ' ']
    line2 = [' ', ' ', ' ']
    line3 = [' ', ' ', ' ']
    grid = [line1, line2, line3]
    return grid

def select_symbol():
    symbol=input("Select player (X or O): ").upper()
    if symbol == "X" or symbol=="O":
        return symbol
    else:
        print("Invalid symbol, try again")
        select_symbol()

def print_grid(grid):
    for line in grid:
        print(line)

def move(grid,symbol,coordinates):
    row,col =coordinates
    if grid[row][col]==" ":
        grid[row][col]=symbol
    else:
        print(f"{coordinates}")
        print("invalid coordinates, there is already a symbol there")

def assign_symbol(player1):
    if player1 == "X":
        return "O"
    else:
        return "X"
def convert_coordinates(coordinates):
    valid=[0,1,2]
    data=[]
    for i in coordinates:
        
        if int(i) not in valid:
            return False
        
        else:
            try:
                data.append(int(i))
            except:
                print("invalid coordinates, try again")
                return False

    if len(data)!=2:
        print("invalid coordinates, try again")
        return False
    elif len(data)== 2:
        return data
    

def turns(var):
    if var%2==0:
        return player1
    else:
        return player2

def input_move():
    inputted_move=input("Insert coordinates (row & column): ")
    converted=convert_coordinates(inputted_move)
    return converted

def check_win(grid):
    line1=grid[0]
    line2=grid[1]
    line3=grid[2]
    for line in grid:#check rows
        if " " not in line:
            for symbol in line:
                if line.count(symbol)==3:
                    print(f"player {symbol} wins")
                    return True
                else:
                    continue
    else:
        column1=[line1[0],line2[0],line3[0]]
        column2=[line1[1],line2[1],line3[1]]
        column3=[line1[2],line2[2],line3[2]]
        col_grid=[column1,column2,column3]
        for line in col_grid:#check cols
            if " " not in line:
                for symbol in line:
                    if line.count(symbol)==3:
                        print(f"player {symbol} wins")
                        return True
                    else:
                        continue
        else:
            diagonal1=[line1[0],line2[1],line3[2]]
            diagonal2=[line1[2],line2[1],line3[0]]
            diag_grid=[diagonal1,diagonal2]
            for line in diag_grid:
                if " " not in line:
                    for symbol in line:
                        if line.count(symbol)==3:
                            print(f"player {symbol} wins")
                            return True
                        else:
                            continue
                    

if __name__ == '__main__':
    grid=create_grid()
    
    print_grid(grid)
    player1=select_symbol()
    player2=assign_symbol(player1)
    turn=0
    print(f"Player 1 is {player1} and Player 2 is {player2}")
    while True:
        print(f"player {turns(turn)} turn ")
        inputted=input_move()
        if inputted!=False:
            move(grid,turns(turn),inputted)
        else:
            print("re insert the coordinates ")
            inputted=input_move()
        turn=turn+1
        print_grid(grid)
        if check_win(grid)==True:
            break