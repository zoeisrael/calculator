
import tkinter as tk
import ast
import operator

# Safe arithmetic operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
    ast.Mod: operator.mod,
}

def calculate(expression):
    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](evaluate(node.operand))
        raise ValueError("Invalid expression")

    return evaluate(ast.parse(expression, mode="eval").body)


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("360x520")
        self.root.minsize(320, 450)
        self.root.configure(bg="#10131c")

        self.expression = ""
        self.display = tk.StringVar(value="0")

        screen = tk.Entry(
            root,
            textvariable=self.display,
            font=("Segoe UI", 32),
            justify="right",
            state="readonly",
            readonlybackground="#1b2130",
            fg="white",
            bd=0,
            insertbackground="white"
        )
        screen.pack(fill="x", padx=18, pady=(25, 20), ipady=22)

        buttons = [
            ["AC", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["±", "0", ".", "="],
        ]

        frame = tk.Frame(root, bg="#10131c")
        frame.pack(expand=True, fill="both", padx=12, pady=8)

        for r, row in enumerate(buttons):
            frame.rowconfigure(r, weight=1)
            for c, label in enumerate(row):
                frame.columnconfigure(c, weight=1)

                color = "#30394c"
                if label in ["÷", "×", "−", "+"]:
                    color = "#4657a5"
                elif label == "=":
                    color = "#6c63e8"
                elif label in ["AC", "⌫", "%", "±"]:
                    color = "#252d3d"

                button = tk.Button(
                    frame,
                    text=label,
                    font=("Segoe UI", 17, "bold"),
                    bg=color,
                    fg="white",
                    activebackground="#7787d9",
                    activeforeground="white",
                    relief="flat",
                    bd=0,
                    command=lambda value=label: self.press(value)
                )
                button.grid(
                    row=r, column=c, sticky="nsew",
                    padx=5, pady=5
                )

        root.bind("<Key>", self.keyboard)

    def press(self, value):
        if value == "AC":
            self.expression = ""
        elif value == "⌫":
            self.expression = self.expression[:-1]
        elif value == "±":
            if self.expression:
                self.expression = f"-({self.expression})"
        elif value == "%":
            if self.expression:
                self.expression += "/100"
        elif value == "=":
            try:
                expression = (
                    self.expression.replace("÷", "/")
                    .replace("×", "*")
                    .replace("−", "-")
                )
                result = calculate(expression)
                self.expression = str(result)
            except (ValueError, SyntaxError, ZeroDivisionError,
                    OverflowError):
                self.expression = ""
                self.display.set("Error")
                return
        else:
            symbols = {
                "÷": "/", "×": "*", "−": "-"
            }
            self.expression += symbols.get(value, value)

        self.display.set(self.expression or "0")

    def keyboard(self, event):
        if event.char in "0123456789.+-*/%":
            self.press(event.char)
        elif event.keysym == "Return":
            self.press("=")
        elif event.keysym == "BackSpace":
            self.press("⌫")
        elif event.keysym == "Escape":
            self.press("AC")


if __name__ == "__main__":
    window = tk.Tk()
    Calculator(window)
    window.mainloop()
