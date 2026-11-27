from flask import render_template
from app import app

@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Gaveen'}
    return render_template('index.html', title='My Page', user=user)