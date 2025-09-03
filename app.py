from flask import Flask, render_template, request, redirect, flash
import mysql.connector
import os 
BASE_DIR = os.path.dirname(__file__)
app = Flask(__name__, template_folder=BASE_DIR , static_folder=BASE_DIR)
app.secret_key = 'super-secret'  


db_config = {
    'host': '127.0.0.1',
    'port': 3308,
    'user': 'root',
    'password': '',
    'database': 'e_commerce'
}
from flask import send_from_directory

@app.route('/css/<path:filename>')
def serve_css(filename):
    return send_from_directory('css', filename)

@app.route('/js/<path:filename>')
def serve_js(filename):
    return send_from_directory('js', filename)

@app.route('/assets/<path:filename>')
def serve_assets(filename):
    return send_from_directory('assets', filename)

@app.route('/webfonts/<path:filename>')
def serve_webfonts(filename):
    return send_from_directory('webfonts', filename)


@app.route('/', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('Name')
        email = request.form.get('Email')
        subject = request.form.get('Subjectt')
        message = request.form.get('Message')

        errors = []
        if not name:
            errors.append("Name is required")
        if not email:
            errors.append("Email is required")
        elif '@' not in email:
            errors.append("Invalid email format")
        if not subject:
            errors.append("Subject is required")
        if not message:
            errors.append("Message is required")

        if errors:
            for error in errors:
                flash(error, 'danger')
        else:
            try:
                conn = mysql.connector.connect(**db_config)
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO contact (Name, Email, Subjectt, Message) VALUES (%s, %s, %s, %s)",
                    (name, email, subject, message)
                )
                conn.commit()
                cursor.close()
                conn.close()
                flash("Message sent successfully!", "success")
                return redirect('/')
            except mysql.connector.Error as err:
                flash(f"Database error: {err}", "danger")

    return render_template('index.html')

app.run(debug=1)