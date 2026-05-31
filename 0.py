import tkinter as tk

# =============================================
#   CÀI MẬT KHẨU CỦA BẠN Ở ĐÂY
PASSWORD = "1234"
# =============================================

def lock_screen():
    root = tk.Tk()
    root.title("")
    root.attributes("-fullscreen", True)
    root.attributes("-topmost", True)
    root.configure(bg="#000000")

    # =============================================
    #   PHÍM TẮT THOÁT KHẨN CẤP (khi quên mật khẩu)
    EMERGENCY_HOTKEY = "<Control-Shift-Alt-Q>"
    # =============================================

    MAX_ATTEMPTS = 10
    attempts = [0]
    locked_out = [False]

    root.protocol("WM_DELETE_WINDOW", lambda: None)
    root.bind("<Alt-F4>", lambda e: None)
    root.bind("<Escape>", lambda e: None)
    root.bind(EMERGENCY_HOTKEY, lambda e: root.destroy())

    FONT_MONO = ("Courier New", 14)

    # --- Center container ---
    center = tk.Frame(root, bg="#000000")
    center.place(relx=0.5, rely=0.5, anchor="center")

    # --- Title ---
    tk.Label(
        center,
        text="Windows is locked",
        font=("Courier New", 22, "bold"),
        bg="#000000",
        fg="#ffffff"
    ).pack(pady=(0, 2))

    # --- Separator ---
    tk.Label(
        center,
        text="----------------------------------------",
        font=FONT_MONO,
        bg="#000000",
        fg="#ffffff"
    ).pack()

    # --- Prompt ---
    tk.Label(
        center,
        text="Enter password to unlock:",
        font=FONT_MONO,
        bg="#000000",
        fg="#ffffff"
    ).pack(pady=(14, 4))

    # --- Password entry ---
    entry_var = tk.StringVar()
    entry = tk.Entry(
        center,
        textvariable=entry_var,
        show="*",
        font=FONT_MONO,
        width=24,
        bg="#000000",
        fg="#ffffff",
        insertbackground="#ffffff",
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightcolor="#ffffff",
        highlightbackground="#ffffff",
    )
    entry.pack(ipady=6)
    entry.focus_set()

    # --- Error message ---
    error_var = tk.StringVar()
    error_label = tk.Label(
        center,
        textvariable=error_var,
        font=FONT_MONO,
        bg="#000000",
        fg="#ffffff"
    )
    error_label.pack(pady=(6, 0))

    # --- Blinking cursor line ---
    cursor_label = tk.Label(center, text="", font=FONT_MONO,
                            bg="#000000", fg="#ffffff")
    cursor_label.pack()

    def check_password(event=None):
        if locked_out[0]:
            return
        if entry_var.get() == PASSWORD:
            root.destroy()
        else:
            attempts[0] += 1
            remaining = MAX_ATTEMPTS - attempts[0]
            entry_var.set("")
            if attempts[0] >= MAX_ATTEMPTS:
                locked_out[0] = True
                entry.config(state="disabled")
                error_var.set("LOCKED OUT. Too many failed attempts.")
            else:
                error_var.set(f"Access denied. {remaining} attempt(s) remaining.")
                root.after(2500, lambda: error_var.set(""))

    entry.bind("<Return>", check_password)

    # Keep on top
    def keep_on_top():
        root.lift()
        root.attributes("-topmost", True)
        root.after(500, keep_on_top)

    keep_on_top()
    root.mainloop()


if __name__ == "__main__":
    lock_screen()
