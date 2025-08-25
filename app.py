from flask import Flask, render_template, request, redirect, url_for, flash
import smtplib

app = Flask(__name__)
app.secret_key = "supersecret"  # needed for flash messages

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Contact form route
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        # For now, just print it to terminal (later we set up email sending)
        print(f"New message from {name} ({email}): {message}")

        # Example: send email via Gmail SMTP (replace with your credentials)
        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login("your_email@gmail.com", "your_app_password")  
            server.sendmail(email, "your_email@gmail.com", f"Message from {name}:\n\n{message}")
            server.quit()
            flash("Message sent successfully!", "success")
        except Exception as e:
            print("Error:", e)
            flash("Something went wrong. Try again later.", "error")

        return redirect(url_for('contact'))
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
