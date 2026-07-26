from flask import *
from database import *

patient=Blueprint('patient',__name__)

# @patient.route('/patient_login')
# def patient_home():
#     username=request.args['uname']
#     password=request.args['password']

#     data={}

#     qry="select * from login where username='%s' and password='%s'"%(username,password)
#     res=select(qry)
#     if res:
#         data['status']='success'
#         data['data']=res
#     else:
#         data['status']='failed'
#     print(data,"++++++++++++++=")
#     return data





@patient.route('/api_acccess_caretaker')
def api_acccess_caretaker():
    data={}
    patient_id=request.args['patient_id']

    qry="select caretaker.phone as care_phone from caretaker inner join patient using(caretaker_id) where patient_id=(select patient_id from patient where login_id='%s')"%(patient_id)
    print(qry)
    res=select(qry)
    if res:
        data['status']="success"
        data['data']=res
    else:
        data['status']="failed"
    data['method']="api_acccess_caretaker"
    return str(data)




@patient.route('/patient_register')
def register():
    first_name=request.args['fname']
    last_name=request.args['lname']
    place=request.args['plc']
    dob=request.args['ag']
    username=request.args['user']
    password=request.args['pass']
    phone=request.args['ph']
    gender=request.args['gender']
    

    data={}

    qry="insert into patient values(null,'%s','%s','%s','%s','%s','%s','%s','%s')"%(first_name,last_name,place,dob,username,password,phone,gender)
    insert(qry)

    
@patient.route('/view_reminders')
def view_reminders():
    data={}
    id=request.args['id']
    


    qry="select * from reminder where patient_id=(select patient_id from patient where login_id='%s') and STR_TO_DATE(date, '%%d/%%m/%%Y') = CURDATE()"%(id)
    res=select(qry)

    print(res)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'
    data['method']="viewcat"

    print(data,"+++++++++")
    return str(data)


