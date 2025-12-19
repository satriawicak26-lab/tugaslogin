import tkinter as tk
from tkinter import messagebox

def validate_login():
    username = entry_username.get()
    password = entry_password.get()
    
    # Validasi sederhana 
    if username == "admin" and password == "123":
        messagebox.showinfo("Sukses", "Login berhasil! Selamat datang.")
    
    else:
        messagebox.showerror("Gagal", "Username atau password salah!")
        entry_password.delete(0, tk.END)  # Clear password field/atau untuk menghapus riwayat aktivitas

# Buat window utama
root = tk.Tk()
root.title("Login Form")
root.geometry("350x250")
root.resizable(False, False)

# Title
title_label = tk.Label(root, text="LOGIN")
title_label.pack(pady=20)

# Username
tk.Label(root, text="Username:").pack(pady=5)
entry_username = tk.Entry(root, width=25)
entry_username.pack(pady=5)
entry_username.focus()  # Auto focus ke username

# Password
tk.Label(root, text="Password:",).pack(pady=5)
entry_password = tk.Entry(root, width=25, show="*")
entry_password.pack(pady=5)

# Tombol login
login_btn = tk.Button(root, text="LOGIN", command=validate_login, 
                      width=15,)
login_btn.pack(pady=20)

root.mainloop()
