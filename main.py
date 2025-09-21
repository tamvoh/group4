# imports
from flask import Flask, request, render_template, send_file, redirect, url_for, flash
import re
import os

app = Flask(__name__)

app.secret_key = "saodiao@wq321!003912aoisd!"

"""UPLOAD_FOLDER = "static/uploads" # directory filepath thingy
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER # key that points to the directory above
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'} # checking it's an image"""

@app.route('/')
def homepage():
    return render_template('homepage.html')

@app.route('/notification')
def notification():
    return render_template('notification.html')

@app.route('/pet')
def pet():
    return render_template('pet.html')

@app.route('/streak')
def streak():
    return render_template('streak.html')

if __name__ == '__main__':
    app.run(debug=True)