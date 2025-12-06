from flask import Flask
from flask_jwt_extended import JWTManager
from config import Config
from authmodels import db, bcrypt
from auth import auth_Bp
from protected import protected

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

app.register_blueprint(auth_Bp, url_prefix='/auth')
app.register_blueprint(protected, url_prefix='/api')

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)

#Current api endpoints: POST /auth/register,
# POST /auth/login, GET /api/dashboard
#auth_bp defines all access endpoints, while protected authorized

