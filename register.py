from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import re
import mysql.connector
import pyttsx3


class Register():
    def __init__(self,root):
        self.root=root
        self.root.title('Register Page')
        self.root.geometry('1600x790+0+0')
        
        #text-to-speech
        self.engine=pyttsx3.init()
        self.voices=self.engine.getProperty('voices')
        self.engine.setProperty('voice',self.voices[1].id)
        
        #Variable
        self.name_var=StringVar()
        self.email_var=StringVar()
        self.contact_var=StringVar()
        self.gender_var=StringVar()
        self.country_var=StringVar()
        self.id_var=StringVar()
        self.id_no_var=StringVar()
        self.password=StringVar()
        self.confirm_pass=StringVar()
        self.check_var=IntVar()
    
        
        
        #Images
        self.bg=ImageTk.PhotoImage(file='images/img1.jpg')
        bg_lbl=Label(self.root,image=self.bg,bd=2, relief=RAISED)
        bg_lbl.place(x=0,y=0,relwidth=1,relheight=1)
        
        #logo image
        logo_img=Image.open('images/OIP.jpg')
        logo_img=logo_img.resize((60,60),Image.Resampling.LANCZOS)
        self.photo_logo=ImageTk.PhotoImage(logo_img)
        
        
        #Titel frame
        title_frame=Frame(self.root,bd=1,relief=RIDGE)
        title_frame.place(x=450,y=28,width=550,height=82)
        
        title_lbl=Label(title_frame,image=self.photo_logo,compound=LEFT,text='USER REGISTER FORM',font=('times new roman',30,'bold'),fg='darkblue')
        title_lbl.place(x=10,y=10)
        
        
        #Information frame
        main_frame=Frame(self.root,bd=1,relief=RIDGE)
        main_frame.place(x=450,y=110,width=550,height=620)
        
        #User_name
        user_name=Label(main_frame,text='Username:',font=('times new roman',16,'bold'))
        user_name.grid(row=0,column=0,padx=10,pady=10,sticky=W)
        
        user_entry=ttk.Entry(main_frame,textvariable=self.name_var,font=('times new roman',15,'bold'),width=25)
        user_entry.grid(row=0,column=1,padx=10,pady=10,sticky=W)
        
        #Callback and validation register
        validate_name=self.root.register(self.checkname)
        user_entry.config(validate='key',validatecommand=(validate_name,'%P'))
        
        #Email 
        email_lbl=Label(main_frame,text='Email:',font=('times new roman',16,'bold'))
        email_lbl.grid(row=1,column=0,padx=10,pady=10,sticky=W)
        
        txt_email=ttk.Entry(main_frame, textvariable=self.email_var,font=('times new roman',15,'bold'),width=25)
        txt_email.grid(row=1,column=1,padx=10,pady=10,sticky=W)
        
        # Contact number
        contactNo=Label(main_frame,text='Contact:',font=('times new roman',16,'bold'))
        contactNo.grid(row=2,column=0,padx=10,pady=10,sticky=W)
        
        entry_contact=ttk.Entry(main_frame, textvariable=self.contact_var,font=('times new roman',15,'bold'),width=25)
        entry_contact.grid(row=2,column=1,padx=10,pady=10,sticky=W)
        
        #Callback and validation register
        validate_contact=self.root.register(self.checkcontact)
        entry_contact.config(validate='key',validatecommand=(validate_contact,'%P'))

        
        
        # Gender
        gender_lbl=Label(main_frame,text='Select Gender :',font=('times new roman',16,'bold'))
        gender_lbl.grid(row=3,column=0,padx=10,pady=10,sticky=W)
        
        #Gender_frame
        gender_frame=Frame(main_frame)
        gender_frame.place(x=200,y=160,width=280,height=35)
        
        radio_male=Radiobutton(gender_frame,variable=self.gender_var,value='Male',text='Male',font=("times new roman",15))
        radio_male.grid(row=0,column=0,padx=10,pady=0,sticky=W)
        self.gender_var.set('Male')
        
        radio_female=Radiobutton(gender_frame,variable=self.gender_var,value='Female',text='Female',font=("times new roman",15))
        radio_female.grid(row=0,column=1,padx=10,pady=0,sticky=W)
        
        
        # Country
        select_country=Label(main_frame,text='Select Country:',font=('times new roman',16,'bold'))
        select_country.grid(row=4,column=0,padx=10,pady=10,sticky=W)
        
        
        list=['India','UK','Nepal','Afganistan','Pakistan']
        droplist=OptionMenu(main_frame,self.country_var,*list)
        droplist.config(width=21,font=("time new roman",15),bg='white')
        self.country_var.set('Select your country')
        droplist.grid(row=4,column=1,padx=10,pady=10,sticky=W)
        
        
        # Id Type 
        id_type=Label(main_frame,text="Select ID Type:",font=('time new roman',16,'bold'))
        id_type.grid(row=5,column=0,padx=10,pady=10,sticky=W)
        
        self.combo_id_type=ttk.Combobox(main_frame,textvariable=self.id_var,font=("time new roman",15),justify='center',state="readonly", width=23)
        self.combo_id_type["values"]=("Select your Id","Adhar Card","Passport","Driving Licence")
        self.combo_id_type.grid(row=5,column=1,padx=10,pady=10)
        self.combo_id_type.current(0)
        
        # Id Number
        id_no=Label(main_frame,text="ID Number:",font=('time new roman',16,'bold'))
        id_no.grid(row=6,column=0,padx=10,pady=10,sticky=W)
        
        
        entry_id_no=ttk.Entry(main_frame,textvariable=self.id_no_var,font=("time new roman",15),width=25)
        entry_id_no.grid(row=6,column=1,padx=10,pady=10,sticky=W)
        
        # Password
        s_password=Label(main_frame,text="Password:",font=('time new roman',16,'bold'))
        s_password.grid(row=7,column=0,padx=10,pady=10,sticky=W)
        
        entry_pass=ttk.Entry(main_frame,textvariable=self.password,font=("time new roman",15),width=25)
        entry_pass.grid(row=7,column=1,padx=10,pady=10,sticky=W)
        
        #  Confirm password
        c_password=Label(main_frame,text="Confirm Password:",font=('time new roman',16,'bold'))
        c_password.grid(row=8,column=0,padx=10,pady=10,sticky=W)
        
        entry_confirm=ttk.Entry(main_frame,textvariable=self.confirm_pass,font=("time new roman",15),width=25)
        entry_confirm.grid(row=8,column=1,padx=10,pady=10,sticky=W)
        
        # Check_frame
        check_frame=Frame(main_frame)
        check_frame.place(x=130,y=460,width=400,height=70)
        
        
        check_btn=Checkbutton(check_frame,variable=self.check_var,text='Agree Our Terms & Conditions',font=("time new roman",16),onvalue=1,offvalue=0)
        check_btn.grid(row=0,column=0,padx=10,sticky=W)
        
        self.check_lbl=Label(check_frame,text='',font=("arial",16),fg='red')
        self.check_lbl.grid(row=1,column=0,padx=10,sticky=W)
        
        # Button Frame
        btn_frame=Frame(main_frame)
        btn_frame.place(x=30,y=530,width=480,height=70)
        
        
        save_data=Button(btn_frame,text='Save',command=self.validation,font=("time new roman",16,'bold'),width=12,cursor='hand2',bg='blue',fg='white')
        save_data.grid(row=0,column=0,padx=1,sticky=W)
        
        
        verify_data=Button(btn_frame,command=self.verify_data,text='Verify Data',font=("time new roman",16,'bold'),width=12,cursor='hand2',bg='blue',fg='white')
        verify_data.grid(row=0,column=1,padx=1,sticky=W)
        
        
        clear_data=Button(btn_frame,command=self.clear_data,text='Clear Data',font=("time new roman",16,'bold'),width=12,cursor='hand2',bg='blue',fg='white')
        clear_data.grid(row=0,column=2,padx=1,sticky=W)
        
    # Call back Function   
    def checkname(self,name):
        if name.isalnum():
            return True
        if name=='':
            return True
        else:
            messagebox.showerror('Invalid','Not Allowed'+name[-1])
            
            
    #checkcontact
    def checkcontact(self,contact):
        if contact.isdigit():
            return True
        if len(str(contact))==0:
            return True
        else:
            self.engine.say('Invalid Entry')
            self.engine.runAndWait()
            messagebox.showerror('Invalid','Invalid Entry')
            return False
    
            
    def checkpassword(self,password) :
        if len(password)<=21:
            if re.match("^(?=.*[0-9])(?=.*[a-z])(?=.*[A-Z](?=.*[^a-bA-B0-9]))",password): 
                return True
            else:
                self.engine.say('Enter valid password(Example:Sakshi@123')
                self.engine.runAndWait()
                messagebox.showinfo('Invalid','Enter valid password(Example:Sakshi@123)') 
                return False
        else:
            messagebox.showerror('invalid',"Length try to exceed ")   
            return False 
        
        
    def checkemail(self,email) :
        if len(email)>7:
            if re.match("^([a-zA-Z0-9_\-\.]+)@([a-zA-Z0-9_\-\.]+)\.([a-zA-Z]{2,5})$",email):
                return True
            else:
                self.engine.say('invalid email enter valid user email(example:sakshiurmaliya7@gmail.com')
                self.engine.runAndWait()
                messagebox.showwarning('Alert','invalid email enter valid user email(example:sakshiurmaliya7@gmail.com)') 
        else:
            self.engine.say('Email lenght is too small')
            self.engine.runAndWait()
            messagebox.showinfo('Invalid','Email lenght is too small')           
            
    # validation
    def validation(self):
        if self.name_var.get()=='':
            self.engine.say('Please enter your name')
            self.engine.runAndWait()
            messagebox.showerror('Error','Please enter your name',parent=self.root)
            
        elif self.email_var.get()=='':
            self.engine.say('Please enter your email id')
            self.engine.runAndWait()
            messagebox.showerror('Error','Please enter your email id',parent=self.root) 
            
    
        elif self.contact_var.get()=='' or len(self.contact_var.get())!=10:
            self.engine.say('Please enter your Valid Contact')
            self.engine.runAndWait()
            
            messagebox.showerror('Error','Please enter your Valid Contact',parent=self.root)  
            
            
        elif self.gender_var.get()=='' :
            self.engine.say('Please select your gender')
            self.engine.runAndWait()
            
            messagebox.showerror('Error','Please select your gender',parent=self.root)  
            
            
        elif self.country_var.get()=='' or self.country_var.get()=='Select your country':
            self.engine.say('Please select your country name')
            self.engine.runAndWait()
            
            messagebox.showerror('Error','Please select your country name',parent=self.root) 
            
            
        elif self.id_var.get()=='Select your id' :
            self.engine.say('Please select your id type')
            self.engine.runAndWait()
            messagebox.showerror('Error','Please select your id type',parent=self.root) 
            
        elif self.id_no_var.get()=='' :
            self.engine.say('Please select your id number')
            self.engine.runAndWait()
            messagebox.showerror('Error','Please enter your id no',parent=self.root)   
            
            
        elif len(self.id_no_var.get())!=14 :
            self.engine.say('Please enter 14 digit')
            self.engine.runAndWait()
            messagebox.showerror('Error','Please enter 14 digit',parent=self.root) 
            
            
        elif self.password.get()=='' :
            self.engine.say('Please enter your Password')
            self.engine.runAndWait()
            messagebox.showerror('Error','Please enter your Password',parent=self.root)
            
                
            
        elif self.confirm_pass.get()=='' :
            self.engine.say('Please enter your Confirm Password')
            self.engine.runAndWait()
            messagebox.showerror('Error','Please enter your Confirm Password',parent=self.root)     
              
                  
        
        elif self.password.get()!=self.confirm_pass.get() :
            self.engine.say('Password & Confirm Password must be same')
            self.engine.runAndWait()
            messagebox.showerror('Error','Password & Confirm Password must be same',parent=self.root) 
            
        elif self.email_var.get()!=None and self.password.get()!=None:
            x=self.checkemail(self.email_var.get())        
            y=self.checkpassword(self.password.get())        
                 
        if (x == True)  and (y == True) :
            if self.check_var.get()==0:
                self.engine.say('Please Agree Our Terms & Conditions')
                self.engine.runAndWait()
                self.check_lbl.config(text='Please Agree Our Terms & Conditions',fg='red')
                
            else:
                self.check_lbl.config(text='Checked',fg='green')
                
                try:
                    conn=mysql.connector.connect(host='localhost',username='root',password='Sakshi@123',database='mydata')
                    my_cursur=conn.cursor()
                    my_cursur.execute('insert into register1 values(%s,%s,%s,%s,%s,%s,%s,%s)',(
                        
                                                                                             self.name_var.get(),
                                                                                             self.email_var.get(),
                                                                                             self.contact_var.get(),
                                                                                             self.gender_var.get(),
                                                                                             self.country_var.get(),
                                                                                             self.id_var.get(),
                                                                                             self.id_no_var.get(),
                                                                                             self.password.get(),
                                                                                             
                        
                        
                                                                                          ))
                    conn.commit()
                    conn.close()
                    messagebox.showinfo('Successfully',f'Your registration successfully completed your username:{self.name_var.get()} and password:{self.password.get()}')
                except Exception as es:
                    messagebox.showerror('Error',f'Due to:{str(es)}',parent=self.root)
    
    def verify_data(self):
        data= f'Name:{self.name_var.get()}\nEmail:{self.email_var.get()}\nContact:{self.contact_var.get()}\nGender:{self.gender_var.get()}\nCountry_Name:{self.country_var.get()}\nId:{self.id_var.get()}\nId Number:{self.id_no_var.get()}\nPassword:{self.password.get()}' 
        messagebox.showinfo('Details',data)  
    
    
    def clear_data(self):
        self.name_var.set('')
        self.email_var.set('')
        self.contact_var.set('')
        self.gender_var.set('Male')
        self.country_var.set('Select your country')
        self.id_var.set('Select your id')
        self.id_no_var.set('')
        self.password.set('')
        self.confirm_pass.set('')
        self.check_var.set(0)    
        
                    
            
            
            
                    
    
        
if __name__ =='__main__':
    root=Tk()
    obj=Register(root)
    root.mainloop()        
        