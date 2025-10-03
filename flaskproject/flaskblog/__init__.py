from flask import Flask
from flask_bcrypt import Bcrypt
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
import os




bcrypt = Bcrypt()
login_manager = LoginManager()
db = SQLAlchemy()
login_manager.login_view = 'users.login' #login route function name
login_manager.login_message_category = 'info' #bootstrap class

from flaskblog.config import Config

mail = Mail()

# app.app_context().push()




def current_app(config_class=Config):
    app = Flask(__name__)
    # for using config variables
    app.config.from_object(Config)
    # from flaskblog import routes
    from flaskblog.main.routes import main
    from flaskblog.users.routes import users
    from flaskblog.posts.routes import posts
    from flaskblog.errors.handlers import errors

    app.register_blueprint(main)
    app.register_blueprint(users)
    app.register_blueprint(posts)
    app.register_blueprint(errors)

    bcrypt.init_app(app)
    login_manager.init_app(app)
    db.init_app(app)
    mail.init_app(app)

    return app