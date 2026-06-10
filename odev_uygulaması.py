import tkinter

window = tkinter.Tk()
window.title("python thinker")

my_label = tkinter.Label(window, text="VKİ Ölçme Uygulaması",fg="blue",bg="darkgray",font=("Arial",20))
my_label.pack()


def degerleri_tutma():
    try:
        boy=float(boy_kutu.get())
        kilo=float(kilo_kutu.get())
        boy_metre=boy/100
        vki=kilo/boy_metre ** 2
        if(vki<18.5):
            durum="zayıf"
        elif (vki>=18.5 and vki<=24.9):
            durum="ideal"
        elif(vki>=25 and vki<=29.9):
            durum="yüksek"
        elif(vki>=30 and vki<=39.9):
            durum="cok yüksek"
        else:
            durum="asırı yüksek"
        sonuc_label.config(text=f"{durum}")
    except ValueError:
        print("lütfen kutucuklara sadece sayı giriniz")


boy_label=tkinter.Label(window,text="boy (cm):")
boy_label.pack()

boy_kutu=tkinter.Entry(width=20)
boy_kutu.pack()

kilo_label=tkinter.Label(window,text="kilo (kg):")
kilo_label.pack()

kilo_kutu=tkinter.Entry(width=20)
kilo_kutu.pack()



my_butoon=tkinter.Button(window,text="hesapla",command=degerleri_tutma)
my_butoon.pack()

sonuc_label=tkinter.Label(window,text="",font=("Arial",20))
sonuc_label.pack()
























window.mainloop()