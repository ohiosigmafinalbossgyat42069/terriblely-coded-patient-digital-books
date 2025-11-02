from tkinter import *
from datetime import date
l2 = []
m = Tk()
m.title("Dữ liệu điện tử")
def hide(widget) :
    widget.pack_forget()
def show(widget) :
    widget.pack()
mediciences_labels = []
mediciences_names = []
mediciences_name = []
mediciences_prices = []
mediciences_price = []
def add_medicience() :
    global mediciences_labels
    global mediciences_names
    global mediciences_prices
    global mediciences_name
    global mediciences_price
    mediciences_name += [StringVar()]
    mediciences_price += [StringVar()]
    mediciences_names += [Entry(m,textvariable = mediciences_name[len(mediciences_name)-1])]
    mediciences_names[-1].grid(row = len(mediciences_names)+8,column = 1)
    mediciences_prices += [Entry(m,textvariable = mediciences_price[len(mediciences_price)-1])]
    mediciences_prices[-1].grid(row = len(mediciences_prices)+8,column = 2)
    mediciences_labels += [Label(m,text='Thuốc số '+str(len(mediciences_labels)+1))]
    mediciences_labels[-1].grid(row = len(mediciences_labels)+8,column = 0)
    b2.grid(row = 8+len(mediciences_names))
    b4.grid(row = 9+len(mediciences_names))
    b3.grid(row = 10+len(mediciences_names))
def remove_medicience() :
    global mediciences_labels
    global mediciences_names
    global mediciences_prices
    global mediciences_name
    global mediciences_price
    mediciences_names[-1].destroy()
    mediciences_names.pop()
    mediciences_prices[-1].destroy()
    mediciences_prices.pop()
    mediciences_labels[-1].destroy()
    mediciences_labels.pop()
    mediciences_name.pop()
    mediciences_price.pop()               
    b2.grid(row = 8+len(mediciences_names), column = 3)
    b4.grid(row = 9+len(mediciences_names))
    b3.grid(row = 10+len(mediciences_names))
def search() :
    global l2 
    a = ''
    with open('Dữ liệu bệnh nhân.txt','r',encoding = 'utf-8') as f :
        for i in f :
            a = i.strip().split('|')
            a = [a[0].split(',')]+[a[1].split(',')]+[a[2].split(';')]
            a[2].pop()
            if not (var5.get() and a[0][0] != s8.get()) and not (var6.get() and a[0][1] != s9.get()) and not (var7.get() and a[0][2] != s10.get()) and not (var8.get() and a[0][3] != s11.get()):
                l2 += [a]
    for i in range(len(l2)) :
        li1.insert(i+1,'Tên:'+l2[i][0][0]+' Địa chỉ:'+l2[i][0][1]+' Ngày'+l2[i][0][2]+' Bệnh/Triệu chứng:'+l2[i][0][3])
def selection() :
    global mediciences_labels
    global mediciences_names
    global mediciences_prices
    global mediciences_name
    global mediciences_price
    for i in mediciences_labels :
        i.destroy()
    for i in mediciences_names :
        i.destroy()
    for i in mediciences_prices :
        i.destroy()
    mediciences_labels = []
    mediciences_prices = []
    mediciences_names = []
    mediciences_price = []
    mediciences_name = []
    selected = li1.curselection()
    s1.set(l2[selected[0]][0][0])
    s2.set(l2[selected[0]][0][1])
    s3.set(l2[selected[0]][0][2])
    s4.set(l2[selected[0]][0][3])
    s5.set(l2[selected[0]][1][0])
    s6.set(l2[selected[0]][1][1])
    s7.set(l2[selected[0]][1][2])
    var1.set(False)
    var2.set(True)
    var3.set(True)
    var4.set(True)
    toggle_date()
    toggle_2()
    toggle_3()
    toggle_4()
    for i in l2[selected[0]][2] :
        a = i.split(',')
        print(a[0])
        add_medicience()
        mediciences_name[-1].set(a[0])
        mediciences_price[-1].set(a[0])
Label(m, text='Tên').grid(row=0)
Label(m, text='Địa chỉ').grid(row=1)
Label(m, text='Triệu chứng/bệnh').grid(row=4)
Label(m, text='Thông số bổ sung').grid(row=5)
Label(m, text='Tên thuốc').grid(row=8, column=1)
Label(m, text='Giá thuốc(viết bằng số) ').grid(row=8, column=2)
Label(m, text='Truy suất dữ liệu').grid(row=1, column = 4)

l3 = Label(m, text='Ngày tháng')

li1 = Listbox(m, height = 6, width = 25,selectmode = BROWSE)
li1.grid(row = 7, column = 4, rowspan = 6,columnspan = 3)

b1 = Button(m, text='Thêm Thuốc', width=20, command=add_medicience)
b2 = Button(m, text='Bớt Thuốc', width=10, command=remove_medicience)
b5 = Button(m, text='Truy suất', width=10, command = search)
b6 = Button(m, text='Đọc',width=10,command=selection)

b1.grid(row=8)
b2.grid(row=9, column = 3)
b5.grid(row=6, column = 4)
b6.grid(row=13, column = 4)

s1 = StringVar()
s2 = StringVar()
s3 = StringVar()
s4 = StringVar()

s5 = StringVar()
s6 = StringVar()
s7 = StringVar()

s8 = StringVar()
s9 = StringVar()
s10= StringVar()
s11= StringVar()

e1 = Entry(m,textvariable = s1)
e2 = Entry(m,textvariable = s2)
e3 = Entry(m,textvariable = s3)
e4 = Entry(m,textvariable = s4)

e5 = Entry(m,textvariable = s5)
e6 = Entry(m,textvariable = s6)
e7 = Entry(m,textvariable = s7)

e8= Entry(m,textvariable = s8)
e9= Entry(m,textvariable = s9)
e10=Entry(m,textvariable = s10)
e11=Entry(m,textvariable = s11)

e1.grid(row=0, column=1)
e2.grid(row=1, column=1)
e4.grid(row=4,column=1)
var1 = BooleanVar()
var2 = BooleanVar()
var3 = BooleanVar()
var4 = BooleanVar()
var5 = BooleanVar()
var6 = BooleanVar()
var7 = BooleanVar()
var8 = BooleanVar()
def toggle_date():
    if var1.get():
        e3.grid_remove()
        l3.grid_remove()
    else:
        e3.grid(row=3, column=1)
        l3.grid(row=3)
def toggle_2():
    if var2.get():
        e5.grid(row=5, column=2)
    else :
        e5.grid_remove()
def toggle_3():
    if var3.get():
        e6.grid(row=6, column=2)
    else :
        e6.grid_remove()
def toggle_4():
    if var4.get():
        e7.grid(row=7, column=2)
    else :
        e7.grid_remove()
def toggle_5():
    if var5.get():
        e8.grid(row=2, column=5)
    else :
        e8.grid_remove()
def toggle_6():
    if var6.get():
        e9.grid(row=3, column=5)
    else :
        e9.grid_remove()
def toggle_7():
    if var7.get():
        e10.grid(row=4, column=5)
    else :
        e10.grid_remove()
def toggle_8():
    if var8.get():
        e11.grid(row=5, column=5)
    else :
        e11.grid_remove()
        
Checkbutton(m, text='ngày hôm nay', variable=var1, command = toggle_date).grid(row=2, column = 0)
Checkbutton(m, text='nhiệt độ', variable=var2, command = toggle_2).grid(row=5, column=1)
Checkbutton(m, text='nhịp tim', variable=var3, command = toggle_3).grid(row=6, column=1)
Checkbutton(m, text='huyết áp', variable=var4, command = toggle_4).grid(row=7, column=1)

Checkbutton(m, text='Tên                          ', variable=var5, command = toggle_5).grid(row=2, column = 4)
Checkbutton(m, text='Địa chỉ                    ', variable=var6, command = toggle_6).grid(row=3, column=4)
Checkbutton(m, text='Ngày tháng           ', variable=var7, command = toggle_7).grid(row=4, column=4)
Checkbutton(m, text='Bệnh/Triệu chứng', variable=var8, command = toggle_8).grid(row=5, column=4)

def testificate():
    name = s1.get()
    if name=='' :
        name='Không có dữ liệu'
    address = s2.get()
    if address=='' :
        address='Không có dữ liệu'
    if var1.get() :
        day = str(date.today())
    else :
        day = s3.get()
    disease = s4.get()
    if disease=='' :
        disease='Không có dữ liệu'
    temprature = s5.get()
    if temprature=='' :
        temprature='Không có dữ liệu'
    heartrate = s6.get()
    if heartrate=='' :
        heartrate='Không có dữ liệu'
    bloodpressure = s7.get() 
    if bloodpressure=='' :
        bloodpressure='Không có dữ liệu'
    l = []
    for i in range(len(mediciences_name)) :
        l += [(mediciences_name[i].get(), mediciences_price[i].get())]
    string1 = name+','+address+','+day+','+disease
    string2 = temprature+','+heartrate+','+bloodpressure
    string3 = ''
    for i in l :
        string3 += i[0] + ',' + i[1] + ';'
    with open("Dữ liệu bệnh nhân.txt", 'a', encoding = 'utf-8') as f:
        f.write(string1+'|'+string2+'|'+string3+"\n")
def sum_price() :
    s = 0
    for i in mediciences_price :
        s += int(i.get())
    l1 = Label(m,text = str(s))
    l1.grid(row = (9+len(mediciences_names)), column = 2)
b3 = Button(m, text = "Lưu", width = 20, command = testificate)
b3.grid(row=10)
b4 = Button(m, text = "Tính Tổng", width = 20, command=sum_price)
b4.grid(row=9)

men = Menu(m)
m.config(menu=men)
m1 = Menu(men)
men.add_cascade(label='Tính Năng', menu=m1)

toggle_date()
m.mainloop()