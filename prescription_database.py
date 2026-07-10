
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime as dt
from docx_project import print_prescription

window = ctk.CTk()
window.geometry('600x750')
window.title('Prescription')
FONT_TITLE = ("arial", 14)


def save_prescription():
    data = []
    id_ = id_entry.get().strip()
    name = name_entry.get().strip()
    age = age_entry.get().strip()
    gender = gender_choice(option)
    date = date_entry.get().strip()
    bp = bp_entry.get()
    temp = t_entry.get()
    pr = pr_entry.get()
    inj = inj_entry.get()
    tab = tab_entry.get()
    syr = syr_entry.get()

    if (id_ and name and age and gender and date) and (bp or temp or pr) or (inj or tab or syr):
        for i in id_, name, age, gender, date, bp, temp, pr, inj, tab, syr:
            data.append(i)

        for i in id_entry, name_entry, age_entry, date_entry, bp_entry, t_entry, pr_entry, inj_entry, tab_entry, syr_entry:
            i.delete(0, 'end')
        gender_option.set("gender")
        name_entry.focus()
        print_prescription(name, id_, age, gender, date, bp, temp, pr, inj, tab, syr)
        messagebox.showinfo(title='Info', message='Prescription has been saved')

    else:
        messagebox.showerror(title='Error', message='Please fill the blanks')

#------------------------------------top frame-------------------------------------

patience_info = ctk.CTkFrame(window, fg_color="azure", corner_radius=0, bg_color="black")

patience_info.place(relx=0, rely=0, relwidth=1, relheight=0.22)

label_hospital_name = ctk.CTkLabel(patience_info, text='Health Hospital', font=("arial", 24, "bold"))
label_hospital_name.place(relx=0.5, rely=0.3, anchor='center')

id_label = ctk.CTkLabel(patience_info, text="ID:", font=FONT_TITLE)
id_label.place(relx=0.03, rely=0.89, anchor='center')

id_entry = ctk.CTkEntry(patience_info, width=100)
id_entry.place(relx=0.19, rely=0.89, anchor='center')

name_label = ctk.CTkLabel(patience_info, text="Name:", font=FONT_TITLE)
name_label.place(relx=0.05, rely=0.7, anchor='center')

name_entry = ctk.CTkEntry(patience_info, width=100)
name_entry.place(relx=0.19, rely=0.7, anchor='center')

age_label = ctk.CTkLabel(patience_info, text="Age:", font=FONT_TITLE)
age_label.place(relx=0.31, rely=0.7, anchor='center')

age_entry = ctk.CTkEntry(patience_info, width=70)
age_entry.place(relx=0.42, rely=0.7, anchor='center')

gender_label = ctk.CTkLabel(patience_info, text="Gender:", font=FONT_TITLE)
gender_label.place(relx=0.54, rely=0.7, anchor='center')

option = ""
def gender_choice(choice):
    global option
    option = choice
    return choice


gender_option = ctk.CTkOptionMenu(patience_info, values=['Male', 'Female'], width=60, command=gender_choice)
gender_option.place(relx=0.66, rely=0.7, anchor='center')

date_label = ctk.CTkLabel(patience_info, text="Date:", font=FONT_TITLE)
date_label.place(relx=0.76, rely=0.7, anchor='center')

DATE = dt.now().strftime("%Y/%m/%d")

date_entry = ctk.CTkEntry(patience_info, placeholder_text=DATE, width=110)
date_entry.place(relx=0.9, rely=0.7, anchor='center')

#------------------------------------left frame-------------------------------------

vital_sign = ctk.CTkFrame(window, fg_color="azure", corner_radius=0, bg_color="black")
vital_sign.place(relx=0, rely=0.22, relwidth=0.25, relheight=0.78)

label_title = ctk.CTkLabel(vital_sign, text='Vital Signs:', font=('arial', 18, 'italic'))
label_title.place(relx=0.35, rely=0.05, anchor='center')

blood_pre_label = ctk.CTkLabel(vital_sign, text='BP:', font=FONT_TITLE)
blood_pre_label.place(relx=0.15, rely=0.24, anchor='center')

bp_entry = ctk.CTkEntry(vital_sign, width=110, placeholder_text="blood pressure")
bp_entry.place(relx=0.6, rely=0.24, anchor='center')

temperature_label = ctk.CTkLabel(vital_sign, text='T:', font=FONT_TITLE)
temperature_label.place(relx=0.12, rely=0.3, anchor='center')

t_entry = ctk.CTkEntry(vital_sign, width=110, placeholder_text="temperature")
t_entry.place(relx=0.6, rely=0.3, anchor='center')

pulse_rate_label = ctk.CTkLabel(vital_sign, text='PR:', font=FONT_TITLE)
pulse_rate_label.place(relx=0.15, rely=0.36, anchor='center')

pr_entry = ctk.CTkEntry(vital_sign, width=110, placeholder_text="pulse rate")
pr_entry.place(relx=0.6, rely=0.36, anchor='center')


#------------------------------------right frame -----------------------------------

drag = ctk.CTkFrame(window, fg_color="azure", corner_radius=0)
drag.place(relx=0.25, rely=0.22, relwidth=0.75, relheight=0.78)

label_title_drag = ctk.CTkLabel(drag, text='Rx:', font=("arial", 20, "bold"))
label_title_drag.place(relx=0.05, rely=0.03, anchor='center')

label_injection = ctk.CTkLabel(drag, text='1. Inj:', font=FONT_TITLE)
label_injection.place(relx=0.05, rely=0.2, anchor='w')

inj_entry = ctk.CTkEntry(drag, width=300)
inj_entry.place(relx=0.6, rely=0.2, anchor='center')

label_tablet = ctk.CTkLabel(drag, text='2. Tab:', font=FONT_TITLE)
label_tablet.place(relx=0.05, rely=0.3, anchor='w')

tab_entry = ctk.CTkEntry(drag, width=300)
tab_entry.place(relx=0.6, rely=0.3, anchor='center')

label_syrup = ctk.CTkLabel(drag, text='3. Syr:', font=FONT_TITLE)
label_syrup.place(relx=0.05, rely=0.4, anchor='w')

syr_entry = ctk.CTkEntry(drag, width=300)
syr_entry.place(relx=0.6, rely=0.4, anchor='center')

save_btn = ctk.CTkButton(drag, text='Save', width=100, height=40, corner_radius=5, command=save_prescription)
save_btn.place(relx=0.5, rely=0.9, anchor='center')

window.mainloop()
