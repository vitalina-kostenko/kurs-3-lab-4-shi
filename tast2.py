
import tkinter as tk
from tkinter import messagebox


def count_substring(string: str, substring: str) -> int:

    if not substring:
        return 0

    occurrences = 0
    sub_len = len(substring)
    str_len = len(string)

    for i in range(str_len - sub_len + 1):
        if string[i:i + sub_len] == substring:
            occurrences += 1

    return occurrences


def count_substring_while(string: str, substring: str) -> int:

    if not substring:
        return 0

    occurrences = 0
    start = 0

    while True:
        pos = string.find(substring, start)
        if pos == -1:
            break
        occurrences += 1
        start = pos + 1

    return occurrences


def count_substring_recursive(string: str, substring: str, start: int = 0) -> int:
    if not substring or start > len(string) - len(substring):
        return 0

    if string[start:start + len(substring)] == substring:
        return 1 + count_substring_recursive(string, substring, start + 1)
    else:
        return count_substring_recursive(string, substring, start + 1)


def run_gui():
    history = []

    def calculate():
        string = entry_string.get()
        substring = entry_substring.get()

        if not string:
            messagebox.showwarning("Увага", "Введіть основний рядок!")
            return
        if not substring:
            messagebox.showwarning("Увага", "Введіть підрядок для пошуку!")
            return

        case_sensitive = var_case.get()
        if not case_sensitive:
            s = string.lower()
            sub = substring.lower()
        else:
            s = string
            sub = substring

        result_for = count_substring(s, sub)
        result_while = count_substring_while(s, sub)
        result_recursive = count_substring_recursive(s, sub)

        verify = string.lower().count(sub) if not case_sensitive else string.count(substring)

        mode = "з урахуванням регістру" if case_sensitive else "без урахування регістру"
        entry = (
            f"Рядок: \"{string}\"\n"
            f"  Підрядок: \"{substring}\" ({mode})\n"
            f"  Метод FOR:       {result_for}\n"
            f"  Метод WHILE:     {result_while}\n"
            f"  Метод РЕКУРСІЯ:  {result_recursive}\n"
            f"  Перевірка count(): {verify}\n"
        )

        history.append(entry)
        text_history.config(state="normal")
        text_history.insert(tk.END, f"--- Запит {len(history)} ---\n{entry}\n")
        text_history.see(tk.END)
        text_history.config(state="disabled")

        result_text.set(
            f"Кількість входжень \"{substring}\" у рядок: {result_for}\n"
            f"(FOR: {result_for}, WHILE: {result_while}, "
            f"РЕКУРСІЯ: {result_recursive}, count(): {verify})"
        )

    def clear_all():
        entry_string.delete(0, tk.END)
        entry_substring.delete(0, tk.END)
        result_text.set("")

    root = tk.Tk()
    root.title("Лабораторна 3 — Завдання 2 (підрахунок входжень підрядка)")
    root.geometry("750x520")
    root.resizable(False, False)

    frame = tk.Frame(root, padx=15, pady=10)
    frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(frame, text="Основний рядок:").grid(row=0, column=0, sticky="w")
    entry_string = tk.Entry(frame, width=60)
    entry_string.grid(row=0, column=1, columnspan=2, padx=5, pady=3, sticky="w")

    tk.Label(frame, text="Підрядок для пошуку:").grid(row=1, column=0, sticky="w")
    entry_substring = tk.Entry(frame, width=30)
    entry_substring.grid(row=1, column=1, padx=5, pady=3, sticky="w")

    var_case = tk.BooleanVar(value=True)
    tk.Checkbutton(
        frame,
        text="З урахуванням регістру",
        variable=var_case,
    ).grid(row=2, column=0, columnspan=2, sticky="w", pady=3)

    btn_frame = tk.Frame(frame)
    btn_frame.grid(row=3, column=0, columnspan=3, pady=5)
    tk.Button(btn_frame, text="Підрахувати", command=calculate, width=15).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Очистити", command=clear_all, width=15).pack(side=tk.LEFT, padx=5)

    result_text = tk.StringVar(value="")
    tk.Label(
        frame,
        textvariable=result_text,
        justify=tk.LEFT,
        wraplength=700,
        font=("Consolas", 10),
        fg="blue",
    ).grid(row=4, column=0, columnspan=3, sticky="w", pady=5)

    tk.Label(frame, text="Історія запитів:").grid(row=5, column=0, columnspan=3, sticky="w")
    text_history = tk.Text(frame, height=14, width=90, state="disabled", font=("Consolas", 9))
    text_history.grid(row=6, column=0, columnspan=3, pady=3)

    scrollbar = tk.Scrollbar(frame, command=text_history.yview)
    scrollbar.grid(row=6, column=3, sticky="ns")
    text_history.config(yscrollcommand=scrollbar.set)

    root.mainloop()


if __name__ == "__main__":
    run_gui()
