from flask import Flask, render_template, request,redirect,url_for
import json

app = Flask(__name__)
user={}

@app.route('/')
def index():
    return render_template('index.html',user=user)

@app.route('/login', methods=['GET', 'POST'])
def login():
    global user
    msg=""
    if request.args.get("logout"):
        msg="Successfully logged out." 
        user={}

    elif request.args.get("is_login"):
        user_data={}
        with open('data.json', 'r') as json_file:
            user_data = json.load(json_file)
        if request.form['name'] in user_data:
            if(user_data[request.form['name']]['pass']==request.form['pass']):
                user=user_data[request.form['name']]
                return redirect(url_for("index"))
            else:
                msg="Password Failed."
        else:
            msg="No user found! Please Sign up."
        return render_template('login.html',msg=msg)


    elif request.args.get("is_signup"):
        user_data={}
        msg=""
        with open('data.json', 'r') as json_file:
            user_data = json.load(json_file)
        if request.form['name'] in user_data:
            msg="Already User exists."
        elif request.form['pass1']!=request.form['pass2']:
            msg="Password does not match."
        elif len(request.form['pass1'])<8:
            msg="Password should be more than 8 characters."
        else:
            user_data[request.form['name']]={
                'name':request.form['name'], 
                'pass':request.form['pass1'],
                'email':request.form['email'],
                'phone':request.form['phone']
                

            }
            with open('data.json', "w") as json_file:
                json_file.write(json.dumps(user_data, indent=4))
            msg='User created Successfully. Please login to Procceed.'
        return render_template('login.html',msg=msg)

     
    return render_template('login.html',msg=msg)


   

@app.route('/train-booking')
def train_booking():
    if user:
        return render_template('train-booking.html')
    else:
        return render_template('login.html' ,msg="You have to login first.")
if __name__ == "__main__":
    app.run(debug=True)
