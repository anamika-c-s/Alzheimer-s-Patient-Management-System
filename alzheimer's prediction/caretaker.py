import uuid
from flask import *
from database import *

caretaker=Blueprint('caretaker',__name__)



@caretaker.route('/android_login')
def android_login():
    data={}

    username=request.args['uname']
    password=request.args['password']

    qry="select * from login where username='%s' and password='%s'"%(username,password)
    res=select(qry)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'

    print(data,"++++++++++++++//////")

    return str(data)



@caretaker.route('/caretaker_register')
def caretaker_register():
    data={}

    firstname=request.args['fname']
    lastname=request.args['lname']
    email=request.args['email']
    place=request.args['place']
    username=request.args['user']
    password=request.args['pass']
    phone=request.args['ph']
    gender=request.args['gender']
    
    qry="insert into login values(null,'%s','%s','pending')"%(username,password)
    res=insert(qry)

    pqr="insert into caretaker values(null,'%s','%s','%s','%s','%s','%s','%s')"%(res,firstname,lastname,email,phone,gender,place)
    ress=insert(pqr)

    if ress:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'

    return str(data)


@caretaker.route('/reminder_category')
def reminder_category():
    data={}

    Category=request.args['Category']

    qry="insert into reminder_category values(null,'%s')"%(Category)
    res=insert(qry)

    if res:
        data['status']='success'
    else:
        data['status']='failed'
    data['method']="send"
 
    return str(data)

@caretaker.route('/view_reminder_category')
def view_reminder_category():
    data={} 

    qry="select * from reminder_category"
    res=select(qry)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'
    data['method']="viewcat"
    return str(data)


@caretaker.route('/patient_details')
def patient_details():
    data={}

    name=request.args['name']
    blood=request.args['blood']
    dob=request.args['dob']
    height=request.args['height']
    weight=request.args['weight']
    medical=request.args['medical']
    phone=request.args['ph']
    gender=request.args['gender']
    username=request.args['username']
    password=request.args['password']
    id=request.args['id']


    qry1="insert into login values(null,'%s','%s','patient')"%(username,password)
    res=insert(qry1)


    pqr="insert into patient values(null,'%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(res,id,name,gender,dob,phone,blood,height,weight,medical)
    ress=insert(pqr)

    if ress:
        data['status']='success'
        data['data']=ress
    else:
        data['status']='failed'

    return str(data)

@caretaker.route('/view_patients')
def view_patients():
    data={}

    id=request.args['id']
    print(id)
    print("hello")

    # qry="select * from patients where caretaker_id=(select caretaker_id from caretaker where login_id='%s')"%(id)
    qry="select * from patient where caretaker_id='%s'"%(id)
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

@caretaker.route('/complaint')
def complaint():
    data={}
    id=request.args['id']
    complaint=request.args['complaint']

    qry1="insert into complaints values(null,(select caretaker_id from caretaker where login_id='%s'),'%s','pending',curdate())"%(id,complaint)
    res=insert(qry1)
    print(res,"/////////////////helooooooooooooo")

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'

    return str(data)

@caretaker.route('/view_reply')
def view_reply():
    data={}

    id=request.args['id']
    print(id)
    

    qry="select description,reply from complaints where caretaker_id=(select caretaker_id from caretaker where login_id='%s')"%(id)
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

@caretaker.route('/feedback')
def feedback():
    data={}
    id=request.args['id']
    feedback=request.args['feedback']

    qry1="insert into feedback values(null,(select caretaker_id from caretaker where login_id='%s'),'%s',curdate())"%(id,feedback)
    res=insert(qry1)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'

    return str(data)




@caretaker.route('/reminder')
def reminder():
    data={}
    catid=request.args['category_id']
    p_id=request.args['patient_id']
    title=request.args['title']
    description=request.args['description']
    time=request.args['time']
    date=request.args['date']
    

    qry1="insert into reminder values(null,'%s','%s','%s','%s','%s','%s')"%(catid,p_id,title,description,time,date)
    res=insert(qry1)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'

    return str(data)


@caretaker.route('/view_visitor_category')
def view_visitor_category():
    data={} 
    id=request.args['id']

    qry="select * from visitors_category where patient_id='%s'"%(id)
    res=select(qry)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'
    data['method']="viewcat"
    return str(data)

@caretaker.route('/visitor_category')
def visitor_category():
    data={}

    Visitor_Category=request.args['Visitor_Category']
    patientid=request.args['patientid']

    qry="insert into visitors_category values(null,'%s','%s')"%(Visitor_Category,patientid)
    res=insert(qry)

    if res:
        data['status']='success'
    else:
        data['status']='failed'
    data['method']="send"
 
    return str(data)

@caretaker.route('/update_patient')
def update_patient():
    data={}

   
    p_id=request.args['p_id']

    qry="select * from patient where  patient_id='%s'"%(p_id)
    res=select(qry)

    print(res)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'
    data['method']="update_patient"

    print(data,"+++++++++")
    return str(data)


@caretaker.route('/update_pat')
def update_pat():
    data={}

    name=request.args['name']
    blood=request.args['blood']
    dob=request.args['dob']
    height=request.args['height']
    weight=request.args['weight']
    medical=request.args['medical']
    phone=request.args['phone']
    pid=request.args['pid']

    qry="update patient set name='%s',dob='%s',phone='%s',blood_group='%s',height='%s',weight='%s',medical_details='%s' where patient_id='%s'"%(name,dob,phone,blood,height,weight,medical,pid)
    print(qry)
    ress=update(qry)

    print(ress,"///////////////")

    if ress:
        data['status']="success"
    else:
        data['status']="failed"
    data['method']="update"

    return str(data)




from facedetection import *
@caretaker.route('/add_visitors',methods=['get','post'])
def add_visitors():
    data={}
    print("00000000000000000000000000000000000000000")

    first_name=request.form['first_name']
    last_name=request.form['last_name']
    category=request.form['category']
    address=request.form['address']
    dob=request.form['dob']
    gender=request.form['gender']
    image1=request.files['image']

   
    
 
    
    qry="insert into visitors values(null,'%s','%s','%s','%s','%s','%s','pending')"%(category,first_name,last_name,address,gender,dob)
    id1=insert(qry)
    
    pid = str(id1)
    
    isFile = os.path.isdir(r"/static/trainimages/" + pid)  
    print(isFile)
    if not isFile:
        os.mkdir(r'static/trainimages/' + pid)
        path1 = "static/trainimages/" + pid + "/imag1.jpg"
        image1.save(path1)
        print(path1,"--------------------------------")
        
        image2 = request.files['image1']
        path2 = "static/trainimages/" + pid + "/imag2.jpg"
        image2.save(path2)
        
        image3 = request.files['image2']
        path3 = "static/trainimages/" + pid + "/imag3.jpg"
        image3.save(path3)
        enf(r"static/trainimages/")
        
        qry1="update visitors set image='%s' where visitors_id='%s'"%(path1,pid)
        r=update(qry1)
        
 
        if r:
            data['status']="success"
        else:
            data['status']="failed"






    return str(data)

@caretaker.route('/view_visitors')
def view_visitors():
    data={}
    id=request.args['id']
    


    qry="select * from visitors_category inner join visitors using (category_id) where category_id='%s'"%(id)
    res=select(qry)

    print(res)

    if res:
        data['status']='success'
        data['data']=res
    else:
        data['status']='failed'
    data['method']="viewcat"

    print(data,"((((((((((((((+++++++++))))))))))))))")
    return str(data)











       
@caretaker.route('/api_patient_remainder_home')
def api_patient_remainder_home():
    data={}
    patient_id=request.args['patient_id']
    date=datetime.today().strftime('%d/%m/%Y')
    print("Date : ",date)

    
    qry="""SELECT * FROM reminder WHERE patient_id = (SELECT patient_id FROM patient WHERE login_id = '%s') AND date='%s' """%(patient_id,date)
    res=select(qry)
    print(res,"[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]")
    if res:
        data['status']="success"
        data['data']=res
    else:
        data['status']="failed"
    data['method']="view_remainder_home"
        
    return str(data)












from facedetection import *
@caretaker.route('/face_check/',methods=['get','post'])
def face_check():
    data={}
    image=request.files['image']
    idss=request.form['id']
    image.save("static/images/test.jpg")
    path="static/images/test.jpg"
    qh=rec_face_image(path)
    print(qh,idss)
    if qh:
        print("Haiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii",qh[0])
        q="select  * from visitors inner join visitors_category using(category_id) where visitors_id='%s' and patient_id=(select patient_id from patient where login_id='%s')" %(qh[0],idss)
        res=select(q)
        # if res:
        data['data']= "Person is Identified and the name is  "+ res[0]['first_name']+res[0]['last_name'] +"Address is "+res[0]['address'] +"and the category is "+res[0]['category_name']
        data['status']="success1"
        print(data,"ppppppppppppppppppppppppppppppppppppppppppppp")
        # else:
        #     data['data']="unknown person not yet in your visitor list...!"
        #     data['status']="success"
    else:
        print("//"*100)
        data['data']="unknown person detected"
        data['status']="failed"


    return  str(data)



@caretaker.route('/api_patient_update_location')
def api_patient_update_location():
    data={}
    patient_id=request.args['patient_id']
    lati=request.args['lati']
    longi=request.args['longi']


    qry="select * from patient_location where patient_id=(select patient_id from patient where login_id='%s')"%(patient_id)
    res=select(qry)
    if res:
        qry1="update patient_location set latitude='%s and longitude='%s' where patient_id=(select patient_id from patient where login_id='%s')"%(lati,longi,patient_id)
        res1=update(qry1)
        if res1:
            data['status']="success"
        else:
            data['status']="failed"
    else:
        qry2="insert into patient_location values(null,(select patient_id from patient where login_id='%s'),'%s','%s')"%(patient_id,lati,longi)
        res2=insert(qry2)
        if res2:
            data['status']="success"
        else:
            data['status']="failed"
    return str(data)





@caretaker.route('/view_patient_location')
def view_patient_location():
    data={}
    id=request.args['id']

    qry="select * from patient_location where patient_id='%s'"%(id)
    res=select(qry)
    if res:
        data['status']="success"
        data['data']=res
    else:
        data['status']="failed"
    data['method']="loc"


    return str(data)

