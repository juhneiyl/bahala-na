import tkinter as tk
from tkinter import messagebox
import os, sys

VIDEO_PATH = "bahalana.mp4"

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")

        width, height = 500, 500
        screen_w = root.winfo_screenwidth()
        screen_h = root.winfo_screenheight()
        x = (screen_w // 2) - (width // 2)
        y = (screen_h // 2) - (height // 2)
        root.geometry(f"{width}x{height}+{x}+{y}")
        root.resizable(False, False)

        self.frame = tk.Frame(root, bg="#f5f5f5")
        self.frame.pack(fill="both", expand=True)

        self.buttons = []
        self.board = [""] * 9
        self.user = "X"
        self.comp = "O"
        self.game_over = False

        self.create_board()

    def create_board(self):
        for i in range(9):
            b = tk.Button(
                self.frame, text="", font=("Arial", 28), width=4, height=2,
                command=lambda i=i: self.user_move(i)
            )
            b.grid(row=i//3, column=i%3, padx=10, pady=10)
            self.buttons.append(b)

    def user_move(self, index):
        if self.game_over or self.board[index] != "":
            return
        self.board[index] = self.user
        self.buttons[index].config(text=self.user, state="disabled")
        if self.check_win(self.user):
            self.end_game("You win!")
            return
        if self.full_board():
            self.end_game("It's a tie!")
            return
        self.root.after(400, self.computer_move)

    def computer_move(self):
        if self.game_over:
            return
        best_score = -999
        best_move = None
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = self.comp
                score = self.minimax(0, False)
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    best_move = i
        if best_move is not None:
            self.board[best_move] = self.comp
            self.buttons[best_move].config(text=self.comp, state="disabled")

        if self.check_win(self.comp):
            self.lose_sequence()
        elif self.full_board():
            self.end_game("It's a tie!")

    def minimax(self, depth, is_max):
        if self.check_win(self.comp):
            return 1
        if self.check_win(self.user):
            return -1
        if self.full_board():
            return 0

        if is_max:
            best = -999
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = self.comp
                    best = max(best, self.minimax(depth + 1, False))
                    self.board[i] = ""
            return best
        else:
            best = 999
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = self.user
                    best = min(best, self.minimax(depth + 1, True))
                    self.board[i] = ""
            return best

    def check_win(self, symbol):
        wins = [
            (0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)
        ]
        for a,b,c in wins:
            if self.board[a]==self.board[b]==self.board[c]==symbol:
                return True
        return False

    def full_board(self):
        return all(cell != "" for cell in self.board)

    def end_game(self, msg):
        self.game_over = True
        messagebox.showinfo("Game Over", msg)

    def lose_sequence(self):
        self.game_over = True
        for w in self.frame.winfo_children():
            w.destroy()

        msgs = ["You lost!", "You lost!", "Wait...", "hahaha hello crush", "ano kasi eh", "wag na nga, bahala na"]
        lbl = tk.Label(self.frame, text="", font=("Arial", 20), fg="white", bg="black")
        lbl.place(relx=0.5, rely=0.5, anchor="center")
        self.frame.config(bg="black")

        def show_msg(i=0):
            if i < len(msgs):
                lbl.config(text=msgs[i])
                self.root.after(2000, lambda: show_msg(i + 1))
            else:
                self.play_video()

        show_msg(0)

    def play_video(self):
        if not os.path.exists(VIDEO_PATH):
            messagebox.showerror("Error", f"Video not found: {VIDEO_PATH}")
            return

        if sys.platform.startswith("win"):
            os.startfile(VIDEO_PATH)
        elif sys.platform.startswith("darwin"):
            os.system(f"open '{VIDEO_PATH}'")
        else:
            os.system(f"xdg-open '{VIDEO_PATH}'")

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()
