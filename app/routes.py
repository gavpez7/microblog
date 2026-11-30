from flask import render_template
from app import app

@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Gaveen'}
    posts = [
        {
            'author': {'username': 'Gaveen'},
            'body': 'Beautiful day in Sri Lanka!'
        },
        {
            'author': {'username': 'Ann'},
            'body': 'Pumped for Doomsday!'
        }
    ]
    return render_template('index.html', title='My Page', user=user)