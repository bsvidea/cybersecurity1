import tkinter
import socket
import threading


win=tkinter.Tk()
win.title('Client')
win.geometry('300x200')
mc=socket.socket()
rmsg=tkinter.StringVar()
question=tkinter.StringVar()

def readmsg():
    while True:
        x=mc.recv(1000).decode('utf-8')
        rmsg.set(x)
        
        
def connecttoserver():
    mc.connect((socket.gethostname(),1234))
    t1=threading.Thread(target=readmsg,daemon=True)
    t1.start()

def sendquestion():
    mc.send(question.get().encode('utf-8'))
    question.set('')
    
tkinter.Button(win,text='Connect',command=connecttoserver,
               font=('arial',15)).pack()
tkinter.Label(win,textvariable=rmsg).pack()
tkinter.Entry(win,textvariable=question).pack()
tkinter.Button(win,text='Send',command=sendquestion,
               font=('arial',15)).pack()

win.mainloop()

