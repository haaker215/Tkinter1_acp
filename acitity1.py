from tkinter import *
import random
window = Tk()
window.title("Rock Paper Scissors")
window.geometry("400x300")
Label(window, text="Type rock, paper, or scissors:").pack()
entry1 = Entry(window)
entry1.pack()
result_label = Label(window, text="")
result_label.pack()
def game():
    npc = random.choice(["rock", "paper", "scissors"])
    user = entry1.get().lower()
    if user not in ["rock", "paper", "scissors"]:
        result_label.config(text="Error: Please enter rock, paper, or scissors")
        return
    if user == npc:
        result = "Same choice, it's a tie"
    elif user == "rock":
        if npc == "paper":
            result = "I got paper, you lose"
        else:
            result = "I got scissors, you win"
    elif user == "paper":
        if npc == "scissors":
            result = "I got scissors, you lose"
        else:
            result = "I got rock, you win"
    elif user == "scissors":
        if npc == "rock":
            result = "I got rock, you lose"
        else:
            result = "I got paper, you win"
    result_label.config(text=result)
Button(window, text="Play", command=game).pack()
window.mainloop()