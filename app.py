from flask import Flask, render_template, request
import sqlite3
import uuid
from flask_mail import Mail, Message

app = Flask(__name__)

# ---------------- EMAIL CONFIG ----------------
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'artanmayee29@gmail.com'
app.config['MAIL_PASSWORD'] = 'ttqk qbuc towy nwbm'
# ----------------------------------------------

mail = Mail(app)

def get_db_connection():
    return sqlite3.connect("complaints.db")

@app.route("/", methods=["GET", "POST"])
def complaint():
    if request.method == "POST":
        ref_id = str(uuid.uuid4())[:8]

        data = (
            ref_id,
            request.form["state"],
            request.form["district"],
            request.form["city"],
            request.form["area"],
            request.form["street"],
            request.form["issue"],
            request.form.get("description", ""),
            request.form["email"]
        )

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO complaints VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)
        conn.commit()
        conn.close()

        # Send confirmation email
        msg = Message(
            subject="Complaint Submitted Successfully",
            sender=app.config['MAIL_USERNAME'],
            recipients=[request.form["email"]],
            body=f"""
Hello,

Your complaint has been successfully submitted.

Reference ID: {ref_id}

We will look into the issue shortly.

Thank you,
Smart City Lab
"""
        )
        mail.send(msg)

        return f"<h2>Complaint submitted successfully!<br>Reference ID: {ref_id}</h2>"

    return render_template("complaint.html")

if __name__ == "__main__":
    app.run(debug=True)
