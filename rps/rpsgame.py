import tkinter as tk
from tkinter import font
import random

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 ROCK PAPER SCISSORS 🎮")
        self.root.geometry("600x700")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(False, False)
        
        # Game variables
        self.user_score = 0
        self.computer_score = 0
        self.choices = ["ROCK", "PAPER", "SCISSORS"]
        self.emojis = {"ROCK": "🪨", "PAPER": "📄", "SCISSORS": "✂️"}
        
        # Fonts
        self.title_font = font.Font(family="Arial Black", size=24, weight="bold")
        self.score_font = font.Font(family="Arial", size=16, weight="bold")
        self.result_font = font.Font(family="Arial Black", size=20, weight="bold")
        self.button_font = font.Font(family="Arial", size=14, weight="bold")
        
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self.root, bg="#0f3460", pady=15)
        title_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            title_frame,
            text="⚔️ ROCK PAPER SCISSORS ⚔️",
            font=self.title_font,
            bg="#0f3460",
            fg="#e94560"
        )
        title_label.pack()
        
        # Score Board
        score_frame = tk.Frame(self.root, bg="#16213e", pady=20)
        score_frame.pack(fill=tk.X, pady=10)
        
        self.user_score_label = tk.Label(
            score_frame,
            text=f"👤 YOU: {self.user_score}",
            font=self.score_font,
            bg="#16213e",
            fg="#00ff88",
            width=15
        )
        self.user_score_label.pack(side=tk.LEFT, padx=40)
        
        vs_label = tk.Label(
            score_frame,
            text="VS",
            font=self.score_font,
            bg="#16213e",
            fg="#ffffff"
        )
        vs_label.pack(side=tk.LEFT, expand=True)
        
        self.computer_score_label = tk.Label(
            score_frame,
            text=f"🤖 CPU: {self.computer_score}",
            font=self.score_font,
            bg="#16213e",
            fg="#ff5733",
            width=15
        )
        self.computer_score_label.pack(side=tk.RIGHT, padx=40)
        
        # Display Area
        display_frame = tk.Frame(self.root, bg="#1a1a2e", pady=20)
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        # User Choice Display
        user_display_frame = tk.Frame(display_frame, bg="#0f3460", relief=tk.RIDGE, bd=5)
        user_display_frame.pack(side=tk.LEFT, padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        tk.Label(
            user_display_frame,
            text="YOUR CHOICE",
            font=self.score_font,
            bg="#0f3460",
            fg="#00ff88"
        ).pack(pady=10)
        
        self.user_choice_label = tk.Label(
            user_display_frame,
            text="❓",
            font=("Arial", 60),
            bg="#0f3460",
            fg="#ffffff"
        )
        self.user_choice_label.pack(pady=20)
        
        # Computer Choice Display
        comp_display_frame = tk.Frame(display_frame, bg="#0f3460", relief=tk.RIDGE, bd=5)
        comp_display_frame.pack(side=tk.RIGHT, padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        tk.Label(
            comp_display_frame,
            text="CPU CHOICE",
            font=self.score_font,
            bg="#0f3460",
            fg="#ff5733"
        ).pack(pady=10)
        
        self.computer_choice_label = tk.Label(
            comp_display_frame,
            text="❓",
            font=("Arial", 60),
            bg="#0f3460",
            fg="#ffffff"
        )
        self.computer_choice_label.pack(pady=20)
        
        # Result Display
        self.result_label = tk.Label(
            self.root,
            text="CHOOSE YOUR WEAPON!",
            font=self.result_font,
            bg="#1a1a2e",
            fg="#e94560",
            pady=20
        )
        self.result_label.pack()
        
        # Button Frame
        button_frame = tk.Frame(self.root, bg="#1a1a2e", pady=20)
        button_frame.pack()
        
        # Game Buttons
        rock_btn = tk.Button(
            button_frame,
            text="🪨\nROCK",
            font=self.button_font,
            bg="#2d4a7c",
            fg="#ffffff",
            activebackground="#3d5a8c",
            activeforeground="#ffffff",
            width=10,
            height=4,
            cursor="hand2",
            command=lambda: self.play("ROCK")
        )
        rock_btn.grid(row=0, column=0, padx=15)
        
        paper_btn = tk.Button(
            button_frame,
            text="📄\nPAPER",
            font=self.button_font,
            bg="#2d7c4a",
            fg="#ffffff",
            activebackground="#3d8c5a",
            activeforeground="#ffffff",
            width=10,
            height=4,
            cursor="hand2",
            command=lambda: self.play("PAPER")
        )
        paper_btn.grid(row=0, column=1, padx=15)
        
        scissors_btn = tk.Button(
            button_frame,
            text="✂️\nSCISSORS",
            font=self.button_font,
            bg="#7c2d4a",
            fg="#ffffff",
            activebackground="#8c3d5a",
            activeforeground="#ffffff",
            width=10,
            height=4,
            cursor="hand2",
            command=lambda: self.play("SCISSORS")
        )
        scissors_btn.grid(row=0, column=2, padx=15)
        
        # Reset Button
        reset_btn = tk.Button(
            self.root,
            text="🔄 RESET GAME",
            font=self.button_font,
            bg="#e94560",
            fg="#ffffff",
            activebackground="#f95570",
            activeforeground="#ffffff",
            width=20,
            height=2,
            cursor="hand2",
            command=self.reset_game
        )
        reset_btn.pack(pady=10)
    
    def play(self, user_choice):
        # Computer makes random choice
        computer_choice = random.choice(self.choices)
        
        # Update display
        self.user_choice_label.config(text=self.emojis[user_choice])
        self.computer_choice_label.config(text=self.emojis[computer_choice])
        
        # Determine winner
        result = self.determine_winner(user_choice, computer_choice)
        
        # Update score and result
        if result == "WIN":
            self.user_score += 1
            self.result_label.config(
                text="🎉 YOU WIN! 🎉",
                fg="#00ff88"
            )
        elif result == "LOSE":
            self.computer_score += 1
            self.result_label.config(
                text="💀 YOU LOSE! 💀",
                fg="#ff5733"
            )
        else:
            self.result_label.config(
                text="🤝 IT'S A TIE! 🤝",
                fg="#ffcc00"
            )
        
        # Update score labels
        self.user_score_label.config(text=f"👤 YOU: {self.user_score}")
        self.computer_score_label.config(text=f"🤖 CPU: {self.computer_score}")
    
    def determine_winner(self, user, computer):
        if user == computer:
            return "TIE"
        
        winning_combos = {
            "ROCK": "SCISSORS",
            "SCISSORS": "PAPER",
            "PAPER": "ROCK"
        }
        
        if winning_combos[user] == computer:
            return "WIN"
        else:
            return "LOSE"
    
    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.user_choice_label.config(text="❓")
        self.computer_choice_label.config(text="❓")
        self.result_label.config(
            text="CHOOSE YOUR WEAPON!",
            fg="#e94560"
        )
        self.user_score_label.config(text=f"👤 YOU: {self.user_score}")
        self.computer_score_label.config(text=f"🤖 CPU: {self.computer_score}")

# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()