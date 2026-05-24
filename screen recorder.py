from tkinter import *
import pyscreenrec

def start_rec():
    file = Filename.get()
    rec.start_recording(str(file+".mp4"), 30)

def pause_rec():
    rec.pause_recording()

def resume_rec():
    rec.resume_recording()

def stop_rec():
    rec.stop_recording()

def getCoords(event):
    X = event.x
    Y = event.y
    print(f"X:{str(event.x)}\n Y:{str(event.y)}")
    print(type(X))

    if (X == 250) and Y==155:
        start.config(bg="deep blue")

root = Tk()
root.geometry("640x600")
root.title("SCREEN RECORDER APP BY DEREK")
root.config(bg="#FFF")
root.resizable(False, False)

rec = pyscreenrec.ScreenRecorder()

#icon
image_icon = PhotoImage(file="D:\\DEREK\\PYTHON CODES\\img\\naruto.png")
root.iconphoto(False, image_icon)

#background image
bg_image = PhotoImage(file="D:\\DEREK\\PYTHON CODES\\img\\tanjiro.png")
Label(root, image = bg_image, bg="#FFF").place(x=0, y=0)

#headings
lbl = Label(root, text="SCREEN RECORDER", font=("arial", 15, "bold"), relief=SUNKEN)
lbl.pack(pady=20)

rec_image = PhotoImage(file="D:\\DEREK\\PYTHON CODES\\img\\recording img.png")
Label(root,image = rec_image, bd=0).pack(pady=30)

#entry
Filename = StringVar()
entry = Entry(root, textvariable=Filename, width=18, font="arial 15")
entry.place(x=100, y=350)
Filename.set("recordingxxx")


#buttons 
start = Button(root, text="START", font="arial 22", bd=0, bg="#6372CC", command=start_rec)
start.place(x=250, y=155)

resume_img = PhotoImage(file="D:\\DEREK\\PYTHON CODES\\img\\resume button.png", width=160, height=200)
resume = Button(root, image=resume_img, bd=0, bg="#FFF",command =  resume_rec)
resume.place(x=50, y=450)

pause_img = PhotoImage(file="D:\\DEREK\\PYTHON CODES\\img\\pause button.png", width=160, height=200)
pause = Button(root,image = pause_img, bd=0, bg="#FFF", command = pause_rec)
pause.place(x=250, y=450)

stop_img = PhotoImage(file="D:\\DEREK\\PYTHON CODES\\img\\stop button.png", width=160, height=200)
stop = Button(root,image = stop_img, bd=0, bg="#FFF", command=stop_rec)
stop.place(x=450, y=450)

root.bind("<Motion>", getCoords)
root.mainloop()

