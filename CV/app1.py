from flask import Flask, render_template, request
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    host="localhost",
    database="cvproject",
    user="postgres",
    password="Pai@1234"
)

cur = conn.cursor()

@app.route('/')
def home():
    return render_template('cv.html')

@app.route('/contact', methods=['POST'])
def contact():

    fname = request.form['fname']
    lname = request.form['lname']
    email = request.form['email']
    phone = request.form['pho']

    cur.execute(
        "INSERT INTO contact_form (fname, lname, email, phone) VALUES (%s, %s, %s, %s)",
        (fname, lname, email, phone)
    )

    conn.commit()

    return "Form Submitted Successfully"

if __name__ == '__main__':
    app.run(debug=True)