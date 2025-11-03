import tkinter as tk
from tkinter import messagebox, font, ttk
import json
from datetime import datetime

class ModernTodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TaskFlow")
        self.root.geometry("600x800")
        
        # Modern pastel color palette
        self.bg_gradient_top = "#F8F9FE"
        self.bg_gradient_bottom = "#FEF8FB"
        self.card_bg = "#FFFFFF"
        self.primary = "#A78BFA"  # Purple
        self.primary_hover = "#9333EA"
        self.secondary = "#FB7185"  # Pink
        self.success = "#86EFAC"  # Green
        self.warning = "#FDE047"  # Yellow
        self.text_primary = "#1F2937"
        self.text_secondary = "#6B7280"
        self.border = "#E5E7EB"
        
        self.root.configure(bg=self.bg_gradient_top)
        self.tasks = []
        self.filter_mode = "all"  # all, active, completed
        self.load_tasks()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Custom fonts
        title_font = font.Font(family="Segoe UI", size=28, weight="bold")
        subtitle_font = font.Font(family="Segoe UI", size=11)
        task_font = font.Font(family="Segoe UI", size=12)
        button_font = font.Font(family="Segoe UI", size=10, weight="bold")
        
        # Main container with padding
        main_container = tk.Frame(self.root, bg=self.bg_gradient_top)
        main_container.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Header
        header_frame = tk.Frame(main_container, bg=self.bg_gradient_top)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(
            header_frame, 
            text="TaskFlow", 
            font=title_font,
            bg=self.bg_gradient_top,
            fg=self.primary
        )
        title_label.pack(anchor="w")
        
        date_label = tk.Label(
            header_frame,
            text=datetime.now().strftime("%A, %B %d"),
            font=subtitle_font,
            bg=self.bg_gradient_top,
            fg=self.text_secondary
        )
        date_label.pack(anchor="w")
        
        # Stats Cards
        stats_frame = tk.Frame(main_container, bg=self.bg_gradient_top)
        stats_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.total_card = self.create_stat_card(stats_frame, "Total", "0", self.primary)
        self.total_card.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        
        self.active_card = self.create_stat_card(stats_frame, "Active", "0", self.secondary)
        self.active_card.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=4)
        
        self.completed_card = self.create_stat_card(stats_frame, "Done", "0", self.success)
        self.completed_card.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 0))
        
        # Input Card
        input_card = tk.Frame(
            main_container,
            bg=self.card_bg,
            relief=tk.FLAT,
            highlightbackground=self.border,
            highlightthickness=1
        )
        input_card.pack(fill=tk.X, pady=(0, 20))
        
        input_inner = tk.Frame(input_card, bg=self.card_bg)
        input_inner.pack(fill=tk.X, padx=15, pady=15)
        
        # Task input
        self.task_entry = tk.Entry(
            input_inner,
            font=task_font,
            bg=self.card_bg,
            fg=self.text_primary,
            relief=tk.FLAT,
            bd=0,
            insertbackground=self.primary
        )
        self.task_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=10)
        self.task_entry.insert(0, "Add a new task...")
        self.task_entry.bind('<FocusIn>', self.on_entry_focus_in)
        self.task_entry.bind('<FocusOut>', self.on_entry_focus_out)
        self.task_entry.bind('<Return>', lambda e: self.add_task())
        self.task_entry.config(fg=self.text_secondary)
        
        # Priority selector
        self.priority_var = tk.StringVar(value="medium")
        priority_frame = tk.Frame(input_inner, bg=self.card_bg)
        priority_frame.pack(side=tk.LEFT, padx=(10, 10))
        
        priorities = [("🔴", "high"), ("🟡", "medium"), ("🟢", "low")]
        for emoji, priority in priorities:
            rb = tk.Radiobutton(
                priority_frame,
                text=emoji,
                variable=self.priority_var,
                value=priority,
                bg=self.card_bg,
                activebackground=self.card_bg,
                selectcolor=self.card_bg,
                font=font.Font(size=14),
                bd=0,
                cursor="hand2",
                relief=tk.FLAT
            )
            rb.pack(side=tk.LEFT, padx=2)
        
        # Add button
        add_btn = tk.Label(
            input_inner,
            text="+ Add",
            font=button_font,
            bg=self.primary,
            fg="white",
            cursor="hand2",
            padx=20,
            pady=10
        )
        add_btn.pack(side=tk.RIGHT)
        add_btn.bind('<Button-1>', lambda e: self.add_task())
        add_btn.bind('<Enter>', lambda e: add_btn.config(bg=self.primary_hover))
        add_btn.bind('<Leave>', lambda e: add_btn.config(bg=self.primary))
        
        # Filter buttons
        filter_frame = tk.Frame(main_container, bg=self.bg_gradient_top)
        filter_frame.pack(fill=tk.X, pady=(0, 15))
        
        filters = [("All", "all"), ("Active", "active"), ("Completed", "completed")]
        for text, mode in filters:
            btn = tk.Label(
                filter_frame,
                text=text,
                font=subtitle_font,
                bg=self.bg_gradient_top,
                fg=self.text_secondary,
                cursor="hand2",
                padx=15,
                pady=5
            )
            btn.pack(side=tk.LEFT, padx=(0, 10))
            btn.bind('<Button-1>', lambda e, m=mode: self.set_filter(m))
            
            if mode == "all":
                self.all_filter_btn = btn
            elif mode == "active":
                self.active_filter_btn = btn
            else:
                self.completed_filter_btn = btn
        
        # Clear completed button
        clear_btn = tk.Label(
            filter_frame,
            text="🗑️ Clear Completed",
            font=subtitle_font,
            bg=self.bg_gradient_top,
            fg=self.secondary,
            cursor="hand2",
            padx=10,
            pady=5
        )
        clear_btn.pack(side=tk.RIGHT)
        clear_btn.bind('<Button-1>', lambda e: self.clear_completed())
        
        self.update_filter_ui()
        
        # Task list with scrollbar
        task_container = tk.Frame(main_container, bg=self.bg_gradient_top)
        task_container.pack(fill=tk.BOTH, expand=True)
        
        canvas = tk.Canvas(task_container, bg=self.bg_gradient_top, highlightthickness=0)
        scrollbar = tk.Scrollbar(task_container, orient="vertical", command=canvas.yview)
        self.task_frame = tk.Frame(canvas, bg=self.bg_gradient_top)
        
        self.task_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.task_frame, anchor="nw", width=540)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mousewheel
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
        
        self.refresh_tasks()
    
    def create_stat_card(self, parent, label, value, color):
        card = tk.Frame(
            parent,
            bg=self.card_bg,
            relief=tk.FLAT,
            highlightbackground=self.border,
            highlightthickness=1
        )
        
        card_inner = tk.Frame(card, bg=self.card_bg)
        card_inner.pack(padx=15, pady=12)
        
        value_label = tk.Label(
            card_inner,
            text=value,
            font=font.Font(family="Segoe UI", size=20, weight="bold"),
            bg=self.card_bg,
            fg=color
        )
        value_label.pack()
        
        label_widget = tk.Label(
            card_inner,
            text=label,
            font=font.Font(family="Segoe UI", size=9),
            bg=self.card_bg,
            fg=self.text_secondary
        )
        label_widget.pack()
        
        card.value_label = value_label
        return card
    
    def on_entry_focus_in(self, event):
        if self.task_entry.get() == "Add a new task...":
            self.task_entry.delete(0, tk.END)
            self.task_entry.config(fg=self.text_primary)
    
    def on_entry_focus_out(self, event):
        if not self.task_entry.get():
            self.task_entry.insert(0, "Add a new task...")
            self.task_entry.config(fg=self.text_secondary)
    
    def add_task(self):
        task_text = self.task_entry.get().strip()
        if task_text and task_text != "Add a new task...":
            task = {
                'text': task_text,
                'completed': False,
                'priority': self.priority_var.get(),
                'created': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.tasks.insert(0, task)
            self.task_entry.delete(0, tk.END)
            self.task_entry.insert(0, "Add a new task...")
            self.task_entry.config(fg=self.text_secondary)
            self.priority_var.set("medium")
            self.save_tasks()
            self.refresh_tasks()
        else:
            messagebox.showwarning("Empty Task", "Please enter a task!")
    
    def toggle_task(self, index):
        self.tasks[index]['completed'] = not self.tasks[index]['completed']
        self.save_tasks()
        self.refresh_tasks()
    
    def delete_task(self, index):
        del self.tasks[index]
        self.save_tasks()
        self.refresh_tasks()
    
    def edit_task(self, index):
        task = self.tasks[index]
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Task")
        dialog.geometry("400x150")
        dialog.configure(bg=self.card_bg)
        dialog.transient(self.root)
        dialog.grab_set()
        
        tk.Label(
            dialog,
            text="Edit Task",
            font=font.Font(family="Segoe UI", size=14, weight="bold"),
            bg=self.card_bg,
            fg=self.text_primary
        ).pack(pady=15)
        
        entry = tk.Entry(
            dialog,
            font=font.Font(family="Segoe UI", size=11),
            bg=self.bg_gradient_top,
            fg=self.text_primary,
            relief=tk.FLAT,
            bd=0
        )
        entry.pack(fill=tk.X, padx=30, ipady=8)
        entry.insert(0, task['text'])
        entry.focus()
        
        def save_edit():
            new_text = entry.get().strip()
            if new_text:
                self.tasks[index]['text'] = new_text
                self.save_tasks()
                self.refresh_tasks()
                dialog.destroy()
        
        entry.bind('<Return>', lambda e: save_edit())
        
        btn_frame = tk.Frame(dialog, bg=self.card_bg)
        btn_frame.pack(pady=15)
        
        save_btn = tk.Label(
            btn_frame,
            text="Save",
            font=font.Font(family="Segoe UI", size=10, weight="bold"),
            bg=self.primary,
            fg="white",
            cursor="hand2",
            padx=20,
            pady=8
        )
        save_btn.pack(side=tk.LEFT, padx=5)
        save_btn.bind('<Button-1>', lambda e: save_edit())
        
        cancel_btn = tk.Label(
            btn_frame,
            text="Cancel",
            font=font.Font(family="Segoe UI", size=10, weight="bold"),
            bg=self.border,
            fg=self.text_primary,
            cursor="hand2",
            padx=20,
            pady=8
        )
        cancel_btn.pack(side=tk.LEFT, padx=5)
        cancel_btn.bind('<Button-1>', lambda e: dialog.destroy())
    
    def set_filter(self, mode):
        self.filter_mode = mode
        self.update_filter_ui()
        self.refresh_tasks()
    
    def update_filter_ui(self):
        self.all_filter_btn.config(
            fg=self.primary if self.filter_mode == "all" else self.text_secondary,
            font=font.Font(family="Segoe UI", size=11, weight="bold" if self.filter_mode == "all" else "normal")
        )
        self.active_filter_btn.config(
            fg=self.primary if self.filter_mode == "active" else self.text_secondary,
            font=font.Font(family="Segoe UI", size=11, weight="bold" if self.filter_mode == "active" else "normal")
        )
        self.completed_filter_btn.config(
            fg=self.primary if self.filter_mode == "completed" else self.text_secondary,
            font=font.Font(family="Segoe UI", size=11, weight="bold" if self.filter_mode == "completed" else "normal")
        )
    
    def clear_completed(self):
        completed_count = sum(1 for task in self.tasks if task['completed'])
        if completed_count > 0:
            if messagebox.askyesno("Clear Completed", f"Delete {completed_count} completed task(s)?"):
                self.tasks = [task for task in self.tasks if not task['completed']]
                self.save_tasks()
                self.refresh_tasks()
    
    def refresh_tasks(self):
        for widget in self.task_frame.winfo_children():
            widget.destroy()
        
        task_font = font.Font(family="Segoe UI", size=12)
        time_font = font.Font(family="Segoe UI", size=9)
        
        # Filter tasks
        filtered_tasks = []
        for i, task in enumerate(self.tasks):
            if self.filter_mode == "all":
                filtered_tasks.append((i, task))
            elif self.filter_mode == "active" and not task['completed']:
                filtered_tasks.append((i, task))
            elif self.filter_mode == "completed" and task['completed']:
                filtered_tasks.append((i, task))
        
        # Update stats
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task['completed'])
        active = total - completed
        
        self.total_card.value_label.config(text=str(total))
        self.active_card.value_label.config(text=str(active))
        self.completed_card.value_label.config(text=str(completed))
        
        if not filtered_tasks:
            empty_label = tk.Label(
                self.task_frame,
                text="🎯 No tasks yet. Add one above!",
                font=font.Font(family="Segoe UI", size=12),
                bg=self.bg_gradient_top,
                fg=self.text_secondary
            )
            empty_label.pack(pady=50)
            return
        
        for original_index, task in filtered_tasks:
            # Priority colors
            priority_colors = {
                'high': self.secondary,
                'medium': self.warning,
                'low': self.success
            }
            priority_color = priority_colors.get(task.get('priority', 'medium'), self.warning)
            
            task_card = tk.Frame(
                self.task_frame,
                bg=self.card_bg,
                relief=tk.FLAT,
                highlightbackground=self.border,
                highlightthickness=1
            )
            task_card.pack(fill=tk.X, pady=5)
            
            # Priority indicator
            priority_indicator = tk.Frame(task_card, bg=priority_color, width=4)
            priority_indicator.pack(side=tk.LEFT, fill=tk.Y)
            
            # Task content
            content_frame = tk.Frame(task_card, bg=self.card_bg)
            content_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=12)
            
            # Checkbox and text
            top_frame = tk.Frame(content_frame, bg=self.card_bg)
            top_frame.pack(fill=tk.X)
            
            check_var = tk.BooleanVar(value=task['completed'])
            check_btn = tk.Checkbutton(
                top_frame,
                variable=check_var,
                bg=self.card_bg,
                activebackground=self.card_bg,
                command=lambda idx=original_index: self.toggle_task(idx),
                cursor="hand2",
                bd=0,
                highlightthickness=0
            )
            check_btn.pack(side=tk.LEFT, padx=(0, 10))
            
            task_text = tk.Label(
                top_frame,
                text=task['text'],
                font=task_font,
                bg=self.card_bg,
                fg=self.text_secondary if task['completed'] else self.text_primary,
                anchor="w"
            )
            task_text.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            if task['completed']:
                task_text.config(font=font.Font(family="Segoe UI", size=12, overstrike=True))
            
            # Action buttons
            action_frame = tk.Frame(top_frame, bg=self.card_bg)
            action_frame.pack(side=tk.RIGHT)
            
            edit_btn = tk.Label(
                action_frame,
                text="✏️",
                bg=self.card_bg,
                cursor="hand2",
                font=font.Font(size=12),
                padx=5
            )
            edit_btn.pack(side=tk.LEFT, padx=2)
            edit_btn.bind('<Button-1>', lambda e, idx=original_index: self.edit_task(idx))
            
            delete_btn = tk.Label(
                action_frame,
                text="🗑️",
                bg=self.card_bg,
                cursor="hand2",
                font=font.Font(size=12),
                padx=5
            )
            delete_btn.pack(side=tk.LEFT, padx=2)
            delete_btn.bind('<Button-1>', lambda e, idx=original_index: self.delete_task(idx))
            
            # Timestamp
            time_label = tk.Label(
                content_frame,
                text=f"Created: {datetime.strptime(task['created'], '%Y-%m-%d %H:%M:%S').strftime('%b %d, %I:%M %p')}",
                font=time_font,
                bg=self.card_bg,
                fg=self.text_secondary
            )
            time_label.pack(anchor="w", pady=(5, 0))
    
    def save_tasks(self):
        try:
            with open('tasks.json', 'w') as f:
                json.dump(self.tasks, f, indent=2)
        except Exception as e:
            messagebox.showerror("Error", f"Could not save tasks: {str(e)}")
    
    def load_tasks(self):
        try:
            with open('tasks.json', 'r') as f:
                self.tasks = json.load(f)
        except FileNotFoundError:
            self.tasks = []
        except Exception as e:
            messagebox.showerror("Error", f"Could not load tasks: {str(e)}")
            self.tasks = []

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernTodoApp(root)
    root.mainloop()