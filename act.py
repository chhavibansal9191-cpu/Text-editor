from tkinter import *
from tkinter.filedialog import askopenfilename , asksaveasfilename
window = Tk()
window.title("Text editor")
window.geometry("400x500")
window.rowconfigure(0,weight=1)
window.columnconfigure(1,weight=1)
def open_file():
    filepath = askopenfilename(
        [("Text Files", "*.txt"),("All Files", "*.*")]
    )
    if filepath == "":
        return
    file=open(filepath,"r")
    text = file.read()
    file.close()
    txt_edit.delete(1.0,END)
    txt_edit.insert(1.0,text)
    window.title("My text editor -"+filepath)
def save_file():
    filepath = asksaveasfilename(
        defaultextension='.txt'
        [("Text Files", "*.txt"),("All Files", "*.*")]
    )
    if filepath == "":
        return
    text = txt_edit.get(1.0,END)
    file=open(filepath,"w")
    file.write( text )
    file.close()
    window.title("My text editor -"+filepath)
# Create a frame for buttons

fr_buttons = Frame(window)

# Create buttons

btn_open = Button(fr_buttons, text="Open File", command=open_file)

btn_save = Button(fr_buttons, text="Save File", command=save_file)

# Place buttons inside the frame

btn_open.grid(row=0, column=0, padx=5, pady=5)

btn_save.grid(row=1, column=0, padx=5, pady=5)

# Place the frame in the window

fr_buttons.grid(row=0, column=0, sticky="ns")

# Create the text editor

txt_edit = Text(window)

# Place the text editor in the window

txt_edit.grid(row=0, column=1, sticky="nsew")

# Start the application

window.mainloop()