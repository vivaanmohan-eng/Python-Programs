import tkinter
from tkinter.filedialog import *
from tkinter import  *
root = Tk()
root.title('Memorizer')
root.geometry('800x800')
root.config(background='red')

def openFile():
    fin = askopenfile(title = 'Open File')
    if fin is not None:
        listbox.delete()
        items = fin.readlines()
        for item in items:
            #strip function removes space at the beggining or end
            listbox.insert(END,item.strip())

def saveFile():
    fout = asksaveasfile()
    if fout is not None:
        for item in listbox.get(0,END):
            print(item.strip(),file=fout)
        #delete items in listbox
        listbox.delete(0,END)

def addItem():
    listbox.insert(END,item.get())
    item.delete(0,END)

def deleteItem():
    index = listbox.curselection()
    if index:
        listbox.delete(index)


fopen = Button(root,text = 'Open',command=openFile)
ldelete = Button(root,text='Delete list',command=deleteItem)
fsave = Button(root,text = 'Save',command=saveFile)
lAdd = Button(root,text = 'Add item',command=addItem)
item = Entry(root)
frame = Frame(root)

fopen.pack(side=TOP,pady=15)
fsave.pack(side=TOP,pady=15)
ldelete.pack(side=TOP,pady=15)
lAdd.pack(side=TOP,pady=15)
item.pack(side=TOP,pady=15)
frame.pack(side=TOP)

scrollbar = Scrollbar(frame,orient='vertical')
#Adding scroll feature to the listbox
listbox = Listbox(frame,width=70,yscrollcommand=scrollbar.set,
                  bg='white',fg='blue')
for i in range(1,101):
    listbox.insert(END,'List Num ' + str(i))


listbox.pack(side=LEFT,padx=5)
#fill=Y to fill till the height of the container
scrollbar.pack(side=RIGHT,fill=Y)
scrollbar.configure(command=listbox.yview)


root.mainloop()
