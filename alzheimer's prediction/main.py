from flask import *
from public import public
from admin import admin
from doctor import doctor
from patient import patient
from caretaker import caretaker



app=Flask(__name__)

app.register_blueprint(public)
app.register_blueprint(admin)
app.register_blueprint(doctor)
app.register_blueprint(patient)
app.register_blueprint(caretaker)


app.secret_key='abcvd'


app.run(debug=True,host="0.0.0.0",port=5008)  