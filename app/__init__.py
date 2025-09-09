import os
from flask import Flask
from config import Config
from app.extenshions import *
from app.models import User
from flask_login import current_user



def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)


    db.init_app(app)



    @login_manager.user_loader
    def user_loader(user_id):
        return User.query.get(user_id)
    
    
    @app.context_processor
    def inject_user():
        return dict(current_user = current_user)
    

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"


    from app.auth import auth
    from app.routes import main
    app.register_blueprint(auth)
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()


    return app

