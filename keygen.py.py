import tkinter as tk
from tkinter import messagebox, ttk
from license_manager import generate_license_key, get_hwid


class KeygenApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Renat License Keygen · Панель продавца")
        self.root.geometry("540x360")
        self.root.resizable(False, False)
        self.root.configure(bg="#110822")

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        frame = tk.Frame(root, bg="#110822", padx=22, pady=18)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame, text="ГЕНЕРАТОР ЛИЦЕНЗИОННЫХ КЛЮЧЕЙ",
            bg="#110822", fg="#D64BFF", font=("Segoe UI", 12, "bold")
        ).pack(anchor="w")
        tk.Label(
            frame, text="Покупатель копирует свой HWID из окна активации и отправляет его тебе.",
            bg="#110822", fg="#B99BCD", font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(2, 14))

        # Поле HWID
        hwid_row = tk.Frame(frame, bg="#110822")
        hwid_row.pack(fill="x", pady=(0, 10))
        tk.Label(hwid_row, text="HWID покупателя:", bg="#110822", fg="#FFFFFF", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        entry_line = tk.Frame(hwid_row, bg="#110822")
        entry_line.pack(fill="x", pady=(4, 0))
        self.hwid_var = tk.StringVar()
        tk.Entry(
            entry_line, textvariable=self.hwid_var, bg="#1C0F36", fg="#FFFFFF",
            insertbackground="#FFFFFF", relief="flat", font=("Consolas", 11)
        ).pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
        tk.Button(
            entry_line, text="Мой HWID", command=lambda: self.hwid_var.set(get_hwid()),
            bg="#2A164E", fg="#FFFFFF", relief="flat", cursor="hand2", padx=10, pady=5
        ).pack(side="right")

        # Выбор срока
        dur_row = tk.Frame(frame, bg="#110822")
        dur_row.pack(fill="x", pady=(0, 10))
        tk.Label(dur_row, text="Срок действия:", bg="#110822", fg="#FFFFFF", font=("Segoe UI", 9, "bold")).pack(side="left")

        self.amount_var = tk.StringVar(value="30")
        tk.Entry(
            dur_row, textvariable=self.amount_var, width=8, bg="#1C0F36", fg="#FFFFFF",
            insertbackground="#FFFFFF", relief="flat", font=("Segoe UI", 10)
        ).pack(side="left", padx=(10, 8), ipady=4)

        self.unit_var = tk.StringVar(value="Дней")
        unit_combo = ttk.Combobox(
            dur_row, textvariable=self.unit_var,
            values=("Минут (тест)", "Часов", "Дней", "Месяцев (30 дн.)", "Лет (365 дн.)"),
            state="readonly", width=18
        )
        unit_combo.pack(side="left")

        # Заметка (например, ник покупателя)
        note_row = tk.Frame(frame, bg="#110822")
        note_row.pack(fill="x", pady=(0, 12))
        tk.Label(note_row, text="Пометка (ник клиента, необязательно):", bg="#110822", fg="#B99BCD", font=("Segoe UI", 8)).pack(anchor="w")
        self.note_var = tk.StringVar()
        tk.Entry(
            note_row, textvariable=self.note_var, bg="#1C0F36", fg="#FFFFFF",
            insertbackground="#FFFFFF", relief="flat", font=("Segoe UI", 9)
        ).pack(fill="x", pady=(3, 0), ipady=4)

        # Кнопка генерации
        tk.Button(
            frame, text="⚡ Сгенерировать и скопировать ключ", command=self.generate,
            bg="#B53CFF", fg="#FFFFFF", activebackground="#9225D6", activeforeground="#FFFFFF",
            font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2", pady=8
        ).pack(fill="x", pady=(0, 12))

        # Результат
        self.key_var = tk.StringVar()
        tk.Entry(
            frame, textvariable=self.key_var, state="readonly", readonlybackground="#0D0719",
            fg="#43E6B5", relief="flat", font=("Consolas", 9)
        ).pack(fill="x", ipady=6)

    def generate(self) -> None:
        hwid = self.hwid_var.get().strip()
        if not hwid:
            messagebox.showerror("Ошибка", "Вставь HWID покупателя.")
            return
        try:
            amount = int(self.amount_var.get().strip())
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка", "Количество должно быть целым положительным числом.")
            return

        multipliers = {
            "Минут (тест)": 60,
            "Часов": 3600,
            "Дней": 86400,
            "Месяцев (30 дн.)": 30 * 86400,
            "Лет (365 дн.)": 365 * 86400,
        }
        seconds = amount * multipliers[self.unit_var.get()]
        key = generate_license_key(hwid=hwid, duration_seconds=seconds, note=self.note_var.get().strip())
        self.key_var.set(key)
        self.root.clipboard_clear()
        self.root.clipboard_append(key)
        messagebox.showinfo("Готово", "Ключ сгенерирован и скопирован в буфер обмена!")


if __name__ == "__main__":
    root = tk.Tk()
    KeygenApp(root)
    root.mainloop()