# The sensitive data such as Database connection string, secret keys which the app.py files access are stored in this file


SQLALCHEMY_DATABASE_URI = "sqlite:///event_database.db"
SQLALCHEMY_TRACK_MODIFICATIONS = False

SECRET_KEY = "super-secret-key"
