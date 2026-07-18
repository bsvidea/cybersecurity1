import threading
import tkinter
import socket
import time
import workings

win=tkinter.Tk()
win.geometry('400x600')
ss=socket.socket()
macname=socket.gethostname()
ss.bind((macname,1234))
ss.listen(5)
allclients=[]
nclients=tkinter.StringVar()
msg1=tkinter.StringVar()
msgtext=tkinter.StringVar()

def listenforclients():
    while True:
        client=ss.accept()
        allclients.append(client)
        nclients.set(str(len(allclients)))
        t3=threading.Thread(target=lambda x=client[0]:readmessage(x),daemon=True)
        t3.start()

def readmessage(sk):
    while True:
        req=sk.recv(1000).decode('utf-8').lower()
        if 'ram' in req:
            if 'available' in req:
                sk.send(workings.get_available_ram().encode('utf-8'))
            elif 'percent' in req:
                sk.send(workings.get_ram_usage_percent().encode('utf-8'))
            else:
                sk.send(workings.get_ram_info().encode('utf-8'))
        elif 'last closed app' in req:
            sk.send(workings.monitor_closed_apps().encode('utf-8'))
        elif 'send wifi':
            x=workings.getwifiprofiles()
            y='\n'.join(x)
            sk.send(y.encode('utf-8'))
        time.sleep(1)
        
    
def blink():
    while True:
        if msg1.get()=='':
            msg1.set('Waiting for Clients ')
        else:
            msg1.set('')
        time.sleep(.5)
        
def startserver():
    t1=threading.Thread(target=listenforclients,daemon=True)
    t1.start()
    t2=threading.Thread(target=blink,daemon=True)
    t2.start()

def sendmsg():
    for i in allclients:
        i[0].send(msgtext.get().encode('utf-8'))

tkinter.Button(win,text='Start',command=startserver,
               font=('arial',14)).pack()
tkinter.Label(win,textvariable=msg1,font=('arial',16),fg='red').pack()
tkinter.Label(win,textvariable=nclients,font=('arial',20)).pack()

tkinter.Entry(win,textvariable=msgtext).pack()
tkinter.Button(win,text='Send',command=sendmsg).pack()
win.mainloop()
