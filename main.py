import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

HISTORY_FILE = "history.json"

class QuoteGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("800x550")

        self.quotes = [
            {"text": "Будь собой, остальные роли уже заняты.", "author": "Оскар Уайльд", "theme": "Жизнь"},
            {"text": "Знание — сила.", "author": "Фрэнсис Бэкон", "theme": "Образование"},
            {"text": "Делай, что можешь, с тем, что имеешь.", "author": "Теодор Рузвельт", "theme": "Мотивация"},
            {"text": "Счастье — это не цель, а образ жизни.", "author": "Неизвестный", "theme": "Жизнь"},
        ]

        self.history = []

        self.create_widgets()
        self.load_history()

    def create_widgets(self):
        tk.Button(self.root, text="Сгенерировать цитату", command=self.generate_quote).pack(pady=10)

        self.quote_text = tk.Label(self.root, text="", wraplength=700, font=("Arial", 12))
        self.quote_text.pack(pady=10)

        filter_frame = tk.Frame(self.root)
        filter_frame.pack()

        tk.Label(filter_frame, text="Автор:").grid(row=0, column=0)
        tk.Label(filter_frame, text="Тема:").grid(row=0, column=2)

        self.filter_author = tk.Entry(filter_frame)
        self.filter_theme = tk.Entry(filter_frame)

        self.filter_author.grid(row=0, column=1)
        self.filter_theme.grid(row=0, column=3)

        tk.Button(filter_frame, text="Фильтр", command=self.apply_filter).grid(row=0, column=4)

        self.listbox = tk.Listbox(self.root)
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)

        add_frame = tk.Frame(self.root)
        add_frame.pack()

        self.new_text = tk.Entry(add_frame, width=30)
        self.new_author = tk.Entry(add_frame, width=20)
        self.new_theme = tk.Entry(add_frame, width=20)

        self.new_text.grid(row=0, column=0)
        self.new_author.grid(row=0, column=1)
        self.new_theme.grid(row=0, column=2)

        tk.Button(add_frame, text="Добавить цитату", command=self.add_quote).grid(row=0, column=3)

    def generate_quote(self):
        quote = random.choice(self.quotes)
        display = f'{quote["text"]} — {quote["author"]} ({quote["theme"]})'
        self.quote_text.config(text=display)

        self.history.append(quote)
        self.update_list()
        self.save_history()

    def update_list(self, data=None):
        self.listbox.delete(0, tk.END)
        for q in (data if data else self.history):
            self.listbox.insert(tk.END, f'{q["text"]} — {q["author"]} ({q["theme"]})')

    def apply_filter(self):
        author = self.filter_author.get().lower()
        theme = self.filter_theme.get().lower()

        filtered = []
        for q in self.history:
            if author and author not in q["author"].lower():
                continue
            if theme and theme not in q["theme"].lower():
                continue
            filtered.append(q)

        self.update_list(filtered)

    def add_quote(self):
        text = self.new_text.get().strip()
        author = self.new_author.get().strip()
        theme = self.new_theme.get().strip()

        if not text or not author or not theme:
            messagebox.showerror("Ошибка", "Все поля должны быть заполнены.")
            return

        self.quotes.append({"text": text, "author": author, "theme": theme})

        self.new_text.delete(0, tk.END)
        self.new_author.delete(0, tk.END)
        self.new_theme.delete(0, tk.END)

    def save_history(self):
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def load_history(self):
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                self.history = json.load(f)
            self.update_list()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGenerator(root)
    root.mainloop()
