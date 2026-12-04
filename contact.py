from flask import Flask, render_template, request, redirect
from urllib.parse import quote

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    message = request.form.get('message', '').strip()

    if not name or not email or not message:
        return "Please fill all fields", 400
    if '@' not in email or '.' not in email.rsplit('@', 1)[-1]:
        return "Please enter a valid email address", 400

    whatsapp_number = "918233727024"

    whatsapp_message = f"""
New Portfolio Contact!

Name: {name}
Email: {email}
Message: {message}
"""

    whatsapp_url = (
        f"https://wa.me/{whatsapp_number}"
        f"?text={quote(whatsapp_message)}"
    )

    return redirect(whatsapp_url)


if __name__ == '__main__':
    app.run(debug=True)