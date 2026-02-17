from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Registration Form")
root.geometry("400x500")
root.resizable(False, False)

def register():
    username = entry_username.get()
    email = entry_email.get()
    password = entry_password.get()
    confirm = entry_confirm.get()

    if username == "" or email == "" or password == "" or confirm == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    if "@" not in email or "." not in email:
        messagebox.showerror("Error", "Invalid email address!")
        return

    if password != confirm:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    with open("users.txt", "a") as file:
        file.write(f"{username}, {email}, {password}\n")

    messagebox.showinfo("Success", "Registration Successful!")
    clear_fields()

def clear_fields():
    entry_username.delete(0, END)
    entry_email.delete(0, END)
    entry_password.delete(0, END)
    entry_confirm.delete(0, END)

Label(root, text="Registration Form", font=("Arial", 20, "bold")).pack(pady=20)

Label(root, text="Username:", font=("Arial", 12)).pack()
entry_username = Entry(root, width=30)
entry_username.pack(pady=5)

Label(root, text="Email:", font=("Arial", 12)).pack()
entry_email = Entry(root, width=30)
entry_email.pack(pady=5)

Label(root, text="Password:", font=("Arial", 12)).pack()
entry_password = Entry(root, width=30, show="*")
entry_password.pack(pady=5)

Label(root, text="Confirm Password:", font=("Arial", 12)).pack()
entry_confirm = Entry(root, width=30, show="*")
entry_confirm.pack(pady=5)

Button(root, text="Register", width=20, bg="blue", fg="white", command=register).pack(pady=20)

root.mainloop()