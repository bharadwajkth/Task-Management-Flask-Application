# This file is used to:-
# 1. Create Flask App
# 2. Connects Database
# 3. Registers Routes
# 4. Starts the server


from flask import Flask
from routes.web import web_bp

app = Flask(__name__)

app.register_blueprint(web_bp)


if __name__ == '__main__':
    # You can configure host and port here if needed
    app.run(debug=True)


