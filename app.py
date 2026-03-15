from flask import Flask, request, session, redirect

app = Flask(__name__)
app.secret_key = "supersecretkey"

def page_template(title, button_text):
    return f"""
    <html>
    <head>
    <style>
        body {{
            margin:0;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #ff6ec4, #7873f5);
            height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
        }}

        .container {{
            background:white;
            padding:40px;
            border-radius:15px;
            box-shadow:0 10px 25px rgba(0,0,0,0.2);
            text-align:center;
            width:300px;
        }}

        h2 {{
            margin-bottom:20px;
        }}

        input {{
            width:90%;
            padding:10px;
            margin:10px 0;
            border-radius:8px;
            border:1px solid #ccc;
        }}

        button {{
            background:#7873f5;
            color:white;
            border:none;
            padding:10px 20px;
            border-radius:8px;
            cursor:pointer;
        }}

        button:hover {{
            background:#5a54d6;
        }}
    </style>
    </head>

    <body>
        <div class="container">
            <h2>{title}</h2>
            <form method="POST">
                <input type="text" name="username" placeholder="Username" required><br>
                <input type="password" name="password" placeholder="Password" required><br>
                <button type="submit">{button_text}</button>
            </form>
        </div>
    </body>
    </html>
    """

@app.route("/", methods=["GET", "POST"])
def home():

    if "registered_user" in session:
        if request.method == "POST":
            username = request.form.get("username")
            password = request.form.get("password")

            if username == session["registered_user"] and password == session["registered_pass"]:
                return "<h2 style='color:white;text-align:center;margin-top:100px;'>🎉 Login Successful!</h2><body style='background:linear-gradient(45deg,#4e73df,#1cc88a);'></body>"
            else:
                return "<h2 style='color:white;text-align:center;margin-top:100px;'>❌ Wrong Credentials</h2><body style='background:linear-gradient(45deg,#ff4b2b,#ff416c);'></body>"

        return page_template("Login Page", "Login")

    if request.method == "POST":
        session["registered_user"] = request.form.get("username")
        session["registered_pass"] = request.form.get("password")
        print("Registered:", session["registered_user"])
        return redirect("/")

    return page_template("Register Page", "Register")

if __name__ == "__main__":
    app.run()
