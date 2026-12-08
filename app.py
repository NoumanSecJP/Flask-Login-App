from flask import Flask,render_template,request

app=Flask(__name__)
@app.route("/")
def home ():
    return (render_template("home.html"))

@app.route("/login")
def login():
    return (render_template("login.html"))

@app.route("/submit", methods=["POST"])
def submit():

    username=request.form.get("username")
    password=request.form.get("password")
    if username=="noman" and password == "123":
        return (render_template("welcome.html"))
        
    else:
        return ("Invalid Username or Credentials")   

if __name__ == ("__main__"):
    app.run(debug=True)
