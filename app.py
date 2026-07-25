from flask import Flask, render_template, request, redirect
from twilio.rest import Client

app = Flask(__name__)

# 🔑 Twilio Credentials (paste from Twilio)
account_sid = "os.getenv("TWILIO_ACCOUNT_SID")"
auth_token = "os.getenv("TWILIO_AUTH_TOKEN")"

# 📤 Twilio number (YOU BOUGHT THIS)
twilio_number = "+1 478 312 1650"

client = Client(account_sid, auth_token)

# 📥 Receiver numbers (YOUR VERIFIED NUMBERS)
user_numbers = [
    "+918015423802", "+918220413905","6382961985"
]

alert_message = ""

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login_user():
    role = request.form['role']
    if role == "admin":
        return redirect('/admin')
    else:
        return redirect('/user')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/send_alert', methods=['POST'])
def send_alert():
    global alert_message
    alert_message = request.form['message']

    errors = []  # Keep track of any SMS errors

    for number in user_numbers:
        try:
            client.messages.create(
                body=f"🚨 EMERGENCY ALERT: {alert_message}",
                from_=twilio_number,
                to=number
            )
            print(f"SMS sent to {number}")
        except Exception as e:
            print(f"Error sending SMS to {number}: {e}")
            errors.append(f"{number}: {e}")

    return render_template("success.html", errors=errors)

@app.route('/user')
def user():
    return render_template('user.html', alert=alert_message)

if __name__ == '__main__':
    app.run(debug=True)