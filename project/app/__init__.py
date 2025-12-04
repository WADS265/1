from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os

# 初始化SQLAlchemy
db = SQLAlchemy()
# 初始化Migrate
migrate = Migrate()

def create_app():
    app = Flask(__name__, 
                 template_folder=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'templates'),
                 static_folder=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'static'))
    
    # 配置应用
    app.config['SECRET_KEY'] = 'your-secret-key-here'  # 用于加密会话数据
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(app.root_path, 'app.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # 初始化数据库
    db.init_app(app)
    # 初始化迁移
    migrate.init_app(app, db)
    
    # 注册蓝图
    from app.views import main_blueprint
    app.register_blueprint(main_blueprint)
    
    return app