from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

window = Tk()
window.title("My Text Editor")
window.geometry("600x500")

window.rowconfigure(0, minsize = 800, weight = 1)
window.columnconfigure(1, minsize = 800, weight = 1)

def open_file():
    file_path = askopenfilename(filetypes = [("Text Files", "*.txt"), ("All Files", "*.*")])

    if not file_path:
        return

    text_edit.delete(1.0, END)
    
    with open(file_path, "r") as input_file:
        text = input_file.read() 
        text_edit.insert(END, text)
        input_file.close()

    window.title(f"Text Editor - {file_path}")

def save_file():
    file_path = asksaveasfilename(defaultextension = "txt", filetypes = [("Text Files", "*.txt"), ("All Files", "*.*")])

    if not file_path:
        return
    
    with open(file_path, "w") as output_file:
        text = text_edit.get(1.0, END)
        output_file.write(text)

    window.title(f"Text Editor - {file_path}")

text_edit = Text()

frame = Frame(master = window, relief = RAISED, bd = 2)

open_button = Button(frame, text = "Open", command = open_file)
save_button = Button(frame, text = "Save", command = save_file)

open_button.grid(row = 0, column = 0, sticky = "ew", padx = 4, pady = 4)
save_button.grid(row = 1, column = 0, sticky = "ew", padx = 4, pady = 4)

frame.grid(row = 0, column = 0, sticky = "ns")
text_edit.grid(row = 0, column = 1, sticky = "nsew")

window.mainloop()