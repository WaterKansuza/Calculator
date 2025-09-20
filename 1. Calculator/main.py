import tkinter as tk

# pyinstaller --onefile --windowed --icon=myicon.ico app.py
# Set icon ở taskbar trong tương lai

# Lấy file ảnh
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
icon_path = os.path.join(BASE_DIR, "img", "Calculator.ico")

# Set up Screen
screen = tk.Tk()
screen.geometry("500x600")
screen.title("Calculator")

# Widgets
# Change black and white
#def change_button_color():
#    my_button.config(bg="#202020", fg="white")
#change_color_button = tk.Button(screen, text="Change Color", command=change_button_color)
#change_color_button.pack()

# Main
ans = 0
ans_text = tk.Label(screen, text=ans, fg = "white", bg="#202020", font=("Arial", 30, "bold"), justify="right")
ans_text.pack()

# icon
#icon_pic = tk.PhotoImage(file=icon_path) <- Nếu dùng png
#screen.iconphoto(True, icon_pic)
screen.iconbitmap(icon_path)


# Màu nền
screen.config(background="#202020")

# Display
screen.mainloop()
