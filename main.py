from flask import Flask, render_template, request
from flask_mysqldb import MySQL

app = Flask(__name__)

app.secret_key = 'vikas bhai ki jaan'
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'profile'

mysql = MySQL(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/student')
def student():
    return render_template('student.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/ad_entry', methods=['GET', 'POST'])
def ad_entry():
    if request.method == 'POST':
        pass
    return render_template('ad_entry.html')

@app.route('/st_entry', methods=['GET', 'POST'])
def st_entry():
    if request.method == 'POST':
        pass
    return render_template('st_entry.html')

@app.route('/create_profile')
def create_profile():
    return render_template('create_pro.html')

@app.route('/welcome', methods=['POST'])
def welcome():
    name = request.form['name']
    roll = request.form['roll']
    branch = request.form['branch']
    year = request.form['year']
    hostel = request.form['hostel']
    room = request.form['room']
    phone = request.form['phone']
    email = request.form['email']

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO students (name, roll, branch, year, hostel, room, phone, email)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (name, roll, branch, year, hostel, room, phone, email))
    mysql.connection.commit()
    cur.close()

    return render_template('wel_pro.html')

if __name__ == '__main__':
    
    
    app.run(debug=True)
