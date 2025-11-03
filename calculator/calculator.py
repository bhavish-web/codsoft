import tkinter as tk
from tkinter import ttk
import math

class ModernCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Color scheme - Modern dark theme
        self.bg_color = "#1e1e2e"
        self.display_bg = "#2a2a3e"
        self.button_bg = "#3a3a52"
        self.button_hover = "#4a4a62"
        self.operator_bg = "#6366f1"
        self.operator_hover = "#7c3aed"
        self.text_color = "#ffffff"
        
        self.root.configure(bg=self.bg_color)
        
        self.current_input = ""
        self.operation = ""
        self.first_number = None
        
        self.create_widgets()
    
    def create_widgets(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=20)
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        # Display label
        self.display = tk.Label(
            display_frame,
            text="0",
            font=("Segoe UI", 48, "bold"),
            bg=self.display_bg,
            fg=self.text_color,
            anchor="e",
            padx=20,
            pady=20,
            relief=tk.FLAT,
            borderwidth=0
        )
        self.display.pack(fill=tk.BOTH, expand=True)
        
        # Operation indicator
        self.operation_label = tk.Label(
            display_frame,
            text="",
            font=("Segoe UI", 12),
            bg=self.bg_color,
            fg="#9ca3af",
            anchor="e"
        )
        self.operation_label.pack(fill=tk.X, pady=(5, 0))
        
        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=10)
        buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Button layout
        buttons = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]
        
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                if btn_text == '0':
                    colspan = 2
                else:
                    colspan = 1
                
                btn = tk.Button(
                    buttons_frame,
                    text=btn_text,
                    font=("Segoe UI", 20, "bold"),
                    bg=self.button_bg if btn_text not in ['÷', '×', '-', '+', '='] else self.operator_bg,
                    fg=self.text_color,
                    activebackground=self.button_hover if btn_text not in ['÷', '×', '-', '+', '='] else self.operator_hover,
                    activeforeground=self.text_color,
                    relief=tk.FLAT,
                    borderwidth=0,
                    cursor="hand2",
                    command=lambda x=btn_text: self.button_click(x)
                )
                btn.grid(row=i, column=j, columnspan=colspan, sticky="nsew", padx=5, pady=5)
        
        # Configure grid weights
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)
    
    def button_click(self, value):
        if value.isdigit() or value == '.':
            self.current_input += value
            self.update_display(self.current_input)
        
        elif value in ['÷', '×', '-', '+']:
            if self.current_input:
                if self.first_number is not None and self.operation:
                    self.calculate()
                self.first_number = float(self.current_input)
                self.operation = value
                self.operation_label.config(text=f"{self.first_number} {value}")
                self.current_input = ""
        
        elif value == '=':
            if self.first_number is not None and self.current_input and self.operation:
                self.calculate()
        
        elif value == 'C':
            self.clear()
        
        elif value == '±':
            if self.current_input:
                num = float(self.current_input)
                self.current_input = str(-num)
                self.update_display(self.current_input)
        
        elif value == '%':
            if self.current_input:
                num = float(self.current_input)
                self.current_input = str(num / 100)
                self.update_display(self.current_input)
    
    def calculate(self):
        try:
            second_number = float(self.current_input)
            
            if self.operation == '+':
                result = self.first_number + second_number
            elif self.operation == '-':
                result = self.first_number - second_number
            elif self.operation == '×':
                result = self.first_number * second_number
            elif self.operation == '÷':
                if second_number == 0:
                    self.update_display("Error")
                    self.clear()
                    return
                result = self.first_number / second_number
            
            # Format result
            if result == int(result):
                result = int(result)
            else:
                result = round(result, 8)
            
            self.update_display(str(result))
            self.operation_label.config(text="")
            self.current_input = str(result)
            self.first_number = None
            self.operation = ""
            
        except Exception as e:
            self.update_display("Error")
            self.clear()
    
    def update_display(self, text):
        if len(text) > 12:
            text = text[:12]
        self.display.config(text=text if text else "0")
    
    def clear(self):
        self.current_input = ""
        self.operation = ""
        self.first_number = None
        self.update_display("0")
        self.operation_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    calculator = ModernCalculator(root)
    root.mainloop()