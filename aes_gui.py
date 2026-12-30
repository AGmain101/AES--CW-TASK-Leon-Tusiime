# AES-128 Encrypt, Decrypt-- GUI
import tkinter as tk
from tkinter import messagebox
from Crypto.Cipher import AES


# ----SECRET KEY
def make_cipher():
    key = key_entry.get().encode("utf-8")
    if len(key) != 16:
        messagebox.showerror("Key error", "Key must be exactly 16 characters (128 bits).")
        return None
    return AES.new(key, AES.MODE_ECB)


# ---OUTPUT
def show(text):
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, text)


# ENCRYPT---
def encrypt():
    cipher = make_cipher()
    if cipher is None:
        return
    data = input_box.get("1.0", "end-1c").encode("utf-8")
    if not data.strip():
        messagebox.showerror("Message error", "Type a message first.")
        return
    data += b" " * (-len(data) % 16)
    ciphertext = cipher.encrypt(data)
    show(ciphertext.hex(" ").upper())


# --DECRYPT
def decrypt():
    cipher = make_cipher()
    if cipher is None:
        return
    try:
        data = bytes.fromhex(input_box.get("1.0", "end-1c"))
        if not data:
            raise ValueError
        plaintext = cipher.decrypt(data)
        show(plaintext.decode("utf-8").rstrip(" "))
    except ValueError:
        messagebox.showerror("Decryption error", "Wrong key or corrupted data")


# -------WINDOW (GUI)
root = tk.Tk()
root.title("AES-128 Encrypt / Decrypt")

tk.Label(root, text="Message (plaintext to encrypt, or hex ciphertext to decrypt):").pack()
input_box = tk.Text(root, height=5, width=60)
input_box.pack(padx=10)

tk.Label(root, text="Secret key (exactly 16 characters):").pack()
key_entry = tk.Entry(root, width=40, show="*")
key_entry.pack()

tk.Button(root, text="Encrypt", width=12, command=encrypt).pack(pady=5)
tk.Button(root, text="Decrypt", width=12, command=decrypt).pack()

tk.Label(root, text="Output:").pack()
output_box = tk.Text(root, height=5, width=60)
output_box.pack(padx=10, pady=(0, 10))

root.mainloop()
