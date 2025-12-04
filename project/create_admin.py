from app import create_app, db
from app.models import User, Role

app = create_app()
with app.app_context():
    # 创建管理员角色
    role_admin = Role(name='管理员', description='系统管理员')
    db.session.add(role_admin)
    db.session.commit()
    
    # 创建管理员用户
    admin_user = User(username='admin', email='admin@example.com', role_id=role_admin.id)
    admin_user.set_password('admin')
    db.session.add(admin_user)
    db.session.commit()
    
    print('管理员用户已创建')