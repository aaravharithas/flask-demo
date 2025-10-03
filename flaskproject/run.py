from flaskblog import current_app

app = current_app()

# instead of running project in debug mode though terminal: flask --app filename(filename.py) --debug run
# add below code and type in terminal: python filename.py
if __name__ == '__main__':
    app.run(debug=True)