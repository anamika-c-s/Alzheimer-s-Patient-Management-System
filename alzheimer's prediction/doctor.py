from flask import *
from database import *

doctor=Blueprint('doctor',__name__)

@doctor.route('/doctor_home')
def doctor_home():
    return render_template('doctorhome.html')

@doctor.route('/doctor_schedule',methods=['post','get'])
def doctor_schedule():
    if 'submit' in request.form:
        date=request.form['date']
        time=request.form['time']

        print(date,time)

        qry="insert into schedule values(null,'%s','%s','%s','pending')"%(session['doctor'],date,time)
        insert(qry)
    return render_template('doctor_schedule.html')

@doctor.route('/view_appointment',methods=['post','get'])
def view_appointment():
    data={}
    qry="select * from appointment inner join patient using (patient_id) where doctor_id='%s'"%(session['doctor'])
    res=select(qry)
    data['view']=res
            
    return render_template('appointment.html',data=data)

@doctor.route('/patients',methods=['post','get'])
def patients():
    data={}
    id=request.args['id']
    qry="select * from patient where patient_id='%s'"%(id)
    res=select(qry)
    data['view']=res
            
    return render_template('patient_detail.html',data=data)

