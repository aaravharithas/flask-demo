import os

class Config:
    # also add these files into .env file, for securty purpose
    SECRET_KEY = 'eb5a068732d0457e456986a5a3f62be2'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///site.db'
    # for sending mails using gmail
    MAIL_SERVER = 'smtp.googlemail.com'
    MAIL_PORT = 587
    MAIL_TLS = True
    # for email login and password from email is being send

    # MAIL_USERNAME = os.environ.get('EMAIL_USER')
    # MAIL_PASSWORD = os.environ.get('EMAIL_PASS')

    MAIL_USERNAME = 'aaravharithas@gmail.com'
    MAIL_PASSWORD = 'aaravharithas123@'