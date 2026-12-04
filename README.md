# Microblog

A small microblogging web app built with Python and Flask. This is my first Flask project, made while learning Python.

Based on [The Flask Mega-Tutorial](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world) by Miguel Grinberg.

## Progress

- [x] Chapter 1: Hello, World!
- [x] Chapter 2: Templates
- [x] Chapter 3: Web Forms
- [ ] Chapter 4: Database
- [ ] Chapter 5: User Logins

## What it does so far

- Home page with a list of sample posts
- Shared page layout using template inheritance
- Login form with validation and flashed messages

## Built with

- Python
- Flask
- Flask-WTF

## How to run it

1. Clone the repository:
   ```
   git clone https://github.com/YOURNAME/microblog.git
   cd microblog
   ```
2. Create and activate a virtual environment (Windows Command Prompt):
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the packages:
   ```
   pip install flask flask-wtf
   ```
4. Start the app:
   ```
   flask --app microblog run --debug
   ```
5. Open http://localhost:5000 in your browser.

## Project structure

```
microblog/
  app/
    __init__.py      creates the app
    routes.py        pages and what they do
    forms.py         the login form
    templates/
      base.html      shared layout
      index.html     home page
      login.html     login page
  config.py          app settings
  microblog.py       starting point
```

## Credits

Tutorial and original design by [Miguel Grinberg](https://blog.miguelgrinberg.com/).
