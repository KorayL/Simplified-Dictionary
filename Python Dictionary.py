import sys

from tkinter import *
import sv_ttk
from bs4 import BeautifulSoup
import requests

if sys.platform.startswith("win"):
    from ctypes import windll
    windll.shcore.SetProcessDpiAwareness(1)

DEFAULT_FONT_SIZE = 12
current_font_size = DEFAULT_FONT_SIZE

class text(Text):
    def replace_text(self, replace):
        self.configure(state="normal", font=("Calibri", current_font_size))
        output.delete("1.0", END)
        output.insert(INSERT, replace)
        output.configure(state="disabled")

def handle_ctrl_keystroke(event):
    global current_font_size

    if event.keysym in ("plus", "equal", "KP_Add"):
        current_font_size = min(current_font_size + 1, 32)
    elif event.keysym in ("minus", "KP_Subtract"):
        current_font_size = max(current_font_size - 1, 8)
    elif event.keysym == "0":
        current_font_size = DEFAULT_FONT_SIZE
    elif event.keysym in ("q", "w"):
        window.quit()
    else:
        return

    output.configure(font=("Calibri", current_font_size))
    return "break"

def main(event):
    global h

    word = input.get()
    input.delete(0, len(word))
    if word == "exit":
        window.quit()

    if "define" in word or "Define" in word:
        word = word.replace("define ", "")
        word = word.replace("Define", "")

    else:
        try:
            response = requests.get("https://www.merriam-webster.com/dictionary/" + word)
            soup = BeautifulSoup(response.text, "html.parser")
            code = soup.findAll(class_="dtText")

            part_of_speech = soup.find(class_="important-blue-link").getText()
            output_text = f"{word}: {part_of_speech} \n"

            x = 1
            for definition in code:
                output_text = output_text + str(x) + definition.getText() + "\n"
                x = x + 1
                h = h + 1

            output.replace_text(output_text)
            output.configure(height=h)
        except AttributeError:
            output.replace_text("---Error---")
            output.configure(height=2)


window = Tk()
sv_ttk.set_theme("dark")
window.geometry("900x500")
window.title("Dictionary")

input = Entry(bg="white", fg="black", font=("Segoe UI", 15))
input.bind("<Return>", main)
input.configure(insertbackground="black")
input.pack(pady=10)
input.focus()

enter = Button(text="Submit", bg="#2360B5", font=("Segoe UI", 12))
enter.bind("<Button-1>", main)
enter.pack()

h = 2
output = text(bg="#3b3b3b", height=h, width=120)
output.configure(state="disabled")
output.pack(pady=20)

window.bind_all("<Control-KeyPress>", handle_ctrl_keystroke)

window.mainloop()
