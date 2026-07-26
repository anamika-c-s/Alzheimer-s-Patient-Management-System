from flask import *
from database import *

public=Blueprint('public',__name__)

@public.route('/')
def home():
    return render_template('home.html')


@public.route('/login',methods=['post','get'])
def login():
    if 'submit' in request.form:
        username=request.form['username']
        password=request.form['password']

        print(username,password)

        qry="select * from login where username='%s' and password='%s'"%(username,password)
        res=select(qry)
        print(res)
        if res:
            session['log']=res[0]['login_id']

        if res[0]['usertype'] == 'admin':
            return redirect(url_for('admin.admin_home'))  

        if res[0]['usertype'] == 'doctor':
            qry1="select * from doctors where login_id='%s'"%(session['log'])
            res1=select(qry1)
            if res1:
                session['doctor']=res1[0]['doctors_id']
            return redirect(url_for('doctor.doctor_home'))  
        

        if res[0]['usertype'] == 'user':
            qry1="select * from register where login_id='%s'"%(session['log'])
            res1=select(qry1)
            if res1:
                session['user']=res1[0]['regid']
            return redirect(url_for('user.user_home'))
        
    return render_template('login.html')



@public.route('/register',methods=['post','get'])
def register():
    if 'submit' in request.form:
        fname=request.form['fname']
        lname=request.form['lname']
        email=request.form['email']
        phone=request.form['phone']
        place=request.form['place']
        password=request.form['password']
        username=request.form['username']
        qualification=request.form['qualification']

        print(fname,lname,email,phone,place,password,username,qualification)

        qry="insert into login values(null,'%s','%s','doctor')"%(username,password)
        res=insert(qry)
        pqr="insert into doctors values(null,'%s','%s','%s','%s','%s','%s','%s')"%(res,fname,lname,place,phone,email,qualification)
        insert(pqr)

    return render_template('doctor_register.html')