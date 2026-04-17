from tkinter import *

turn =0
game = True
playerx ="x"
playero="o"
curr_player= playerx
board = [[0, 0, 0],
         [0, 0, 0],
         [0, 0, 0]
         ]

# set the value
def set_value(row,column):
    global curr_player
    global game
    if game == False:
        return

    if board[row][column]["text"] == "":
        if curr_player == playerx:
            curr_player = playero
            lb["text"]= curr_player+"' Turn"
            board[row][column]["text"] = playerx
        else:
            curr_player =playerx
            lb["text"]= curr_player+"' Turn"
            board[row][column]["text"] = playero

       
# check the winner
    # column
   
    if board[0][column]["text"] ==  board[1][column]["text"] and board[0][column]["text"] == board[2][column]["text"] and board[1][column]["text"] != "":
        lb["text"] = board[1][column]["text"]+" player is the winner"
        board[0][column]["bg"] = "#00D2D2"
        board[1][column]["bg"] = "#00D2D2"
        board[2][column]["bg"] = "#00D2D2"
        board[0][column]["fg"] = "white"
        board[1][column]["fg"] = "white"
        board[2][column]["fg"] = "white"
        game =False
       
    # row
    elif board[row][0]["text"] ==  board[row][1]["text"] and board[row][0]["text"] == board[row][2]["text"] and board[row][0]["text"] != "":
        lb["text"] = board[row][1]["text"]+" player is the winner"
        board[row][0]["bg"] = "#00D2D2"
        board[row][1]["bg"] = "#00D2D2"
        board[row][2]["bg"] = "#00D2D2"
        board[row][2]["fg"] = "white"
        board[row][1]["fg"] = "white"
        board[row][0]["fg"] = "white"
        game =False
      
    # diagonal
    elif board[0][0]["text"] ==  board[1][1]["text"] and board[0][0]["text"] == board[2][2]["text"] and board[0][0]["text"] != "":
        lb["text"] = board[1][1]["text"]+" player is the winner"
        board[0][0]["bg"] = "#00D2D2"
        board[1][1]["bg"] = "#00D2D2"
        board[2][2]["bg"] = "#00D2D2"
        board[0][0]["fg"] = "white"
        board[1][1]["fg"] = "white"
        board[2][2]["fg"] = "white"
        game =False
       
    # reversed_ diagonal
    elif board[0][2]["text"] ==  board[1][1]["text"] and board[0][2]["text"] == board[2][0]["text"] and  board[0][2]["text"] != "":
        lb["text"] = board[0][2]["text"]+" player is the winner"
        board[0][2]["bg"] = "#00D2D2"
        board[1][1]["bg"] = "#00D2D2"
        board[2][0]["bg"] = "#00D2D2"
        board[0][2]["fg"] = "white"
        board[1][1]["fg"] = "white"
        board[2][0]["fg"] = "white"
        game =False
       
    #check the tie
 
    elif board[0][0]["text"] !="" and board[0][1]["text"] !="" and board[0][2]["text"] !="" and board[1][0]["text"] !="" and board[1][1]["text"] !="" and board[1][2]["text"] !="" and board[2][0]["text"] !="" and board[2][1]["text"] !="" and board[2][2]["text"] !="":       
            lb["text"] = "Tie"  
# reset button
def reset_button():
    global game,curr_player 
    game = True
    lb["text"] = curr_player+"' Turn"
    for i in range(3): 
        for j in range(3):
            board[i][j].config(text ="", background ="#162626")
        

root =Tk()
root.title("tic_tac_toe")
root.configure(bg="black")
root.resizable(0,0)

fr = Frame(root, bg="#0A1111")

lb = Label(fr,text=curr_player+"' Turn", fg="#657B7B", bg= "#0A1111", font=("Arial",24,"bold"), justify="center")
lb.grid(row=0,column=0, columnspan=3)
# board game button
for row in range(3):
    for column in range(3):
        board[row][column]= Button(fr,text="", fg="#9C298B", bg="#162626",font=("Arial",50,"bold"),width=4,height=1,
                                   command=lambda row = row, column = column : set_value(row,column))
        board[row][column].grid(row=row+1,column=column, )
        
s = Label(fr,bg= "#0A1111")
s.grid(row=4,column=1)

reset = Button(fr, text="Reset", fg="#657B7B", bg="#0A1111",font=("Arial",19,"bold"),width=5,padx=8, command= lambda: reset_button())
reset.grid(row=5,column=1)  
fr.pack()

root.update()
root.mainloop()