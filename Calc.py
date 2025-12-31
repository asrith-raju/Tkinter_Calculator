import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("350x450")
        self.root.configure(bg="#2C3E50")

        self.expression = ""
        self.input_text = tk.StringVar()

        self.create_display()
        self.create_buttons()

    def create_display(self):
        display_frame = tk.Frame(self.root, bg="#2C3E50")
        display_frame.pack(fill="both", padx=10, pady=10)

        entry = tk.Entry(
            display_frame,
            textvariable=self.input_text,
            font=("Arial", 22),
            justify="right",
            bd=10,
            relief="flat",
            bg="#ECF0F1"
        )
        entry.pack(fill="both", ipady=10)

    def create_buttons(self):
        btn_frame = tk.Frame(self.root, bg="#2C3E50")
        btn_frame.pack()

        buttons = [
            ('C', 0, 0), ('⌫', 0, 1), ('%', 0, 2), ('/', 0, 3),
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('*', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('+', 3, 3),
            ('(', 4, 0), ('0', 4, 1), (')', 4, 2), ('=', 4, 3),
        ]

        for text, row, col in buttons:
            if text == '=':
                btn = tk.Button(
                    btn_frame, text=text, bg="#27AE60", fg="white",
                    font=("Arial", 14), width=6, height=2,
                    command=self.calculate
                )
            elif text == 'C':
                btn = tk.Button(
                    btn_frame, text=text, bg="#E74C3C", fg="white",
                    font=("Arial", 14), width=6, height=2,
                    command=self.clear
                )
            elif text == '⌫':
                btn = tk.Button(
                    btn_frame, text=text, bg="#F39C12", fg="white",
                    font=("Arial", 14), width=6, height=2,
                    command=self.backspace
                )
            else:
                btn = tk.Button(
                    btn_frame, text=text, bg="#34495E", fg="white",
                    font=("Arial", 14), width=6, height=2,
                    command=lambda t=text: self.press(t)
                )

            btn.grid(row=row, column=col, padx=5, pady=5)

    def press(self, value):
        self.expression += value
        self.input_text.set(self.expression)

    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.expression = result
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.input_text.set("")

    def backspace(self):
        self.expression = self.expression[:-1]
        self.input_text.set(self.expression)


root = tk.Tk()
Calculator(root)
root.mainloop()
