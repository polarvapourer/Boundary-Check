# @Author: Ibrahim Bashir
# @Date: 16 December 2026
# @Version: 1.0.0
# The window for Boundary Check. All the thinking is in rules.py.

# "sys" and "Path" help find the icon file, both in the .py and the .exe version.
import sys
from pathlib import Path

# "tkinter" is Python's built-in kit for making windows.
import tkinter as tk
from tkinter import ttk

import rules

# The .exe unpacks its files into a temporary folder named in sys._MEIPASS.
# When run as a normal script, the files sit next to this one.
HERE = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))


# Builds the window and waits for the user.
def main():
    window = tk.Tk()
    window.title("Boundary Check")
    window.minsize(520, 420)

    # Use our icon in the title bar, if the file is there.
    icon = HERE / "assets" / "boundary.ico"
    if icon.exists() and sys.platform == "win32":
        window.iconbitmap(default=str(icon))

    # A frame is an invisible box that gives the contents some padding.
    frame = ttk.Frame(window, padding=12)
    frame.pack(fill="both", expand=True)

    # Step 1: write expected answers from the words, before choosing the code.
    ttk.Label(frame, text="Rule in words: a team may submit at most two designs.").pack(anchor="w")
    ttk.Label(frame, text="1. Your expected answers (number=yes or number=no):").pack(anchor="w", pady=(10, 0))
    tests_box = ttk.Entry(frame)
    tests_box.pack(fill="x")

    # Step 2: say what the code does.
    ttk.Label(frame, text="2. The comparison and limit in the code:").pack(anchor="w", pady=(10, 0))
    row = ttk.Frame(frame)
    row.pack(anchor="w")
    symbol_box = ttk.Combobox(row, values=list(rules.COMPARE), state="readonly", width=4)
    symbol_box.set("<=")
    symbol_box.pack(side="left")
    limit_box = ttk.Spinbox(row, from_=-1000, to=1000, width=6)
    limit_box.set("2")
    limit_box.pack(side="left", padx=6)

    # The area where the report appears.
    output = tk.Text(frame, height=12, wrap="word", state="disabled")

    # Runs when the button is pressed or Enter is typed.
    def run_check(event=None):
        # Turn typing mistakes into a friendly message instead of a crash.
        try:
            limit = int(limit_box.get())
        except ValueError:
            message = "The limit must be a whole number."
        else:
            try:
                tests = rules.parse_tests(tests_box.get())
                message = rules.report(symbol_box.get(), limit, tests)
            except ValueError as error:
                message = str(error)
        # The text area is read-only, so unlock it, replace the text, lock it again.
        output.config(state="normal")
        output.delete("1.0", "end")
        output.insert("1.0", message)
        output.config(state="disabled")

    ttk.Button(frame, text="Run check", command=run_check).pack(anchor="w", pady=10)
    output.pack(fill="both", expand=True)
    window.bind("<Return>", run_check)
    tests_box.focus()
    window.mainloop()


# Start the program only when this file is run, not when it is imported.
if __name__ == "__main__":
    main()