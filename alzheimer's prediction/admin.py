from flask import *
from database import *

admin=Blueprint('admin',__name__)

@admin.route('/admin_home')
def admin_home():
    return render_template('adminhome.html')

@admin.route('/view_caretakers',methods=['post','get'])
def view_caretakers():
    data={}
    qry="select * from caretaker"
    res=select(qry)
    data['view']=res

    if'action'in request.args:
        action=request.args['action']
        id=request.args['id']

        if action=='accept':
            qry1="update login set usertype='care_taker' where login_id='%s'"%(id)
            update(qry1)
             

        if action=='reject':
            qry2="update login set usertype='rejected' where login_id='%s'"%(id)
            update(qry2)

            
    return render_template('caretakers.html',data=data)

@admin.route('/admin_view_patient',methods=['post','get'])
def view_patient():
    id=request.args['id']
    data={}
    qry="select * from patient where caretaker_id='%s'"%(id)
    res=select(qry)
    data['view']=res
            
    return render_template('patients.html',data=data)

@admin.route('/view_complaints',methods=['post','get'])
def view_complaints():
    data={}
    qry="select * from complaints inner join caretaker using(caretaker_id) where reply='pending'"
    res=select(qry)
    data['view']=res

    if 'action' in request.args:
        action=request.args['action']
        id=request.args['id']
    else:
        action=None

    if action=='reply':
        qry="select * from complaints where complaint_id='%s'"%(id)  
        res=select(qry)
        data['reply']=res

    if 'submit' in request.form:
        reply=request.form['reply']

        qry1="update complaints set reply='%s' where complaint_id='%s'"%(reply,id)
        update(qry1)


            
    return render_template('complaints.html',data=data)

@admin.route('/view_feedback',methods=['post','get'])
def view_feedback():
    data={}
    qry="select * from feedback inner join caretaker using(caretaker_id)"
    res=select(qry)
    data['view']=res
            
    return render_template('feedback.html',data=data)

