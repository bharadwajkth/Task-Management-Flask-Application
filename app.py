# This file is used to:-
# 1. Create Flask App
# 2. Connects Database
# 3. Registers Routes
# 4. Starts the server


from flask import Flask
from routes.web import web_bp
import os
from models.task import db

app = Flask(__name__)

app.config.from_pyfile('config.py', silent=True)
app.config['SECRET_KEy']

try:
    os.makedirs(app.instance_path)
except OSError:
        pass


with app.app_context():
    db.create_all()


app.register_blueprint(web_bp)


if __name__ == '__main__':
    # You can configure host and port here if needed
    app.run(debug=True)


