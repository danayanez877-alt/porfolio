from flask import Flask, render_template
app = Flask(__name__)
@app.route('/')
def inicio ():
    return render_template("base.html")
@app.route('/dana') 
def dana   ():
    return "hola dana" 