from flask import Flask, render_template, request, redirect, url_for, flash
from db import insert_user, fetch_all_users
from dotenv import load_dotenv
import os
import re
import phonenumbers

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "defaultsecret")
#print("secret key is: ")
#print(app.secret_key)

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None


def validate_phone(phone):
    try:
        phone = phone.strip()
        parsed = phonenumbers.parse(phone, "CA")

        return phonenumbers.is_valid_number(parsed) and phonenumbers.is_possible_number(parsed)
    except:
        return False


def validate_postal_code(postal):
    pattern = r"^[A-Za-z]\d[A-Za-z]\s?\d[A-Za-z]\d$"
    return re.match(pattern, postal) is not None

@app.route("/")
def home():
    return render_template("home.html")


@app.route('/form', methods=['GET', 'POST'])
def form():
    data = None

    if request.method == 'POST':
       
        data = {
            'first_name': request.form['first_name'].strip(),
            'last_name': request.form['last_name'].strip(),
            'city': request.form['city'].strip(),
            'country': request.form['country'].strip(),
            'postal_code': request.form['postal_code'].strip(),
            'gender': request.form['gender'].strip(),
            'date_of_birth': request.form['date_of_birth'].strip(),
            'phone': request.form['phone'].strip(),
            'address': request.form['address'].strip(),
            'email': request.form['email'].strip(),
            'state': request.form['state'].strip()
        }


        for key, value in data.items():
            if not value:
                flash(f"{key.replace('_', ' ').title()} is required.", "error")
                return render_template('form.html', data=data)


        if not validate_email(data['email']):
            flash("Invalid email address.", "error")
            return render_template('form.html', data=data)


        if not validate_phone(data['phone']):
            flash("Invalid phone number, should be 10 digits.", "error")
            return render_template('form.html', data=data)

        if not validate_postal_code(data['postal_code']):
            flash("Invalid postal code format.", "error")
            return render_template('form.html', data=data)


        try:
            insert_user(tuple(data.values()))
            flash("Form submitted successfully!", "success")
            return redirect(url_for('display'))
        except Exception as e:
            flash(f"Database error: {e}", "error")
            return render_template('form.html', data=data)


    return render_template('form.html', data=data)


@app.route('/display')
def display():
    users = fetch_all_users()
    print("users list:")
    print(users)
    return render_template('display.html', users=users)

if __name__ == "__main__":
    app.run(debug=True)
