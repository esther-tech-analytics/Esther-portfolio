from flask import Flask, request, render_template, redirect
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)

@app.route('/send-message', methods=['POST'])
def send_message():
    user_name = request.form.get('name')
    user_email = request.form.get('_replyto')
    user_subject = request.form.get('subject')
    user_message = request.form.get('message')

    email_content = f"""
    You have a new portfolio message!
    
    From: {user_name} ({user_email})
    Subject: {user_subject}
    
    Message:
    {user_message}
    """
    
    msg = MIMEText(email_content)
    msg['Subject'] = f"Portfolio: {user_subject}"
    msg['From'] = "dataanalyticswithesther@gmail.com"  # Replace with your actual email address
    msg['To'] = "dataanalyticswithesther@gmail.com"    # Replace with your actual email address

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        
        # Log in using your email and Google App Password
        server.login("dataanalyticswithesther@gmail.com", "aweb hicp ogef qtrv")
        
        server.send_message(msg)
        server.quit()
        
        return "<h1>Success! Message sent to Esther!</h1><a href='index.html'>Go Back Home</a>"
    
    except Exception as e:
        return f"<h1>Oops! Something went wrong: {e}</h1>"

if __name__ == '__main__':
    app.run(port=5000, debug=True)