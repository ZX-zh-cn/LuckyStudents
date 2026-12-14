# -*- coding: UTF-8 -*-
import tkinter as tk
import tkinter.messagebox
import random
Useds=False
using = 0
used = []
Students=[]
root = tk.Tk()
listStu = tk.Listbox(root,font=("黑体", 50),width=10)
def IsUse():
    global Useds
    Useds = True
    tk.messagebox.showinfo("不重复以启用","不重复以启用")
def NoUse():
    global Useds
    Useds = False
    tk.messagebox.showinfo("不重复以禁用","不重复以禁用")
def ChouDaJiang():
    if Useds==False:
        choudaoderen=random.randint(1,45)
        tk.messagebox.showinfo("恭喜你"+str(choudaoderen)+" 你被抽到了","恭喜你"+str(choudaoderen)+" 你被抽到了")
        for j in range(10):
            listStu.insert(0," ")
        listStu.insert(0,choudaoderen)
        
    if Useds:
        if len(used) >= 45:
            tk.messagebox.showinfo("提示","全部45人都抽过了！")
            return
        while True:
            choudaoderen = random.randint(1,45)
            if choudaoderen not in used:
                break
        used.append(choudaoderen)
        tk.messagebox.showinfo("恭喜你"+str(choudaoderen)+" 你被抽到了","恭喜你"+str(choudaoderen)+" 你被抽到了")
        listStu.insert(0, choudaoderen)
def CleanChou():
    global used
    used = []
    tk.messagebox.showinfo("已清空未抽取","已清空未抽取")
    listStu.delete(0,"end")
def main():
    
    for i in range(1,46):
        Students.append(i)
    if __name__ == "__main__":
        print(Students)
    
    
    
    button1 = tk.Button(root, text="可重复",bd=5,width=10,font=("黑体",20) ,command=NoUse)
    button1.place(x=30,y=50)
    button2 = tk.Button(root,text="不可重复",bd=5,width=10,font=("黑体",20),command=IsUse)
    button2.place(x=230,y=50)
    RandomButton = tk.Button(root,text="!!抽大奖!!",bd=5,font=("华文行楷",50,"italic"),command=ChouDaJiang)#抽大奖！！！
    RandomButton.place(x=30,y=150)
    root.title('Title')
    listStu.place(x=400,y=50)
    ClearButton = tk.Button(root,text="清空未抽取",bd=5,font=("华文行楷",20,"italic"),command=CleanChou)
    ClearButton.place(x=30,y=300)
    
    root.geometry("600x400")
    root.resizable(0,0)
    root.mainloop()
if __name__ == "__main__":
    main()
else :
    main()
