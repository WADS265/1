from flask import Blueprint, render_template, request, session, redirect
import datetime
from app.scraper import BaiduNewsScraper

# 创建蓝图
main_blueprint = Blueprint('main', __name__)

from app.models import User, Role, SystemSetting

@main_blueprint.route('/')
def index():
    if 'user_id' not in session:
        return redirect('/login')
    # 用户登录后直接跳转到后台管理页面的用户管理模块
    return redirect('/admin/users')

@main_blueprint.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role.name
            return redirect('/')
        else:
            return render_template('login.html', error='用户名或密码错误')
    else:
        return render_template('login.html')

@main_blueprint.route('/admin/users')
def admin_users():
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取所有用户
    users = User.query.all()
    # 获取所有角色
    roles = Role.query.all()
    # 返回用户管理页面
    return render_template('admin_users.html', users=users, roles=roles)

@main_blueprint.route('/admin/users/add', methods=['POST'])
def admin_users_add():
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取表单数据
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    role_id = request.form['role_id']
    # 创建用户对象
    user = User(username=username, email=email, role_id=role_id)
    user.set_password(password)
    # 保存用户到数据库
    db.session.add(user)
    db.session.commit()
    # 重定向到用户管理页面
    return redirect('/admin/users')

@main_blueprint.route('/admin/users/edit/<int:user_id>', methods=['POST'])
def admin_users_edit(user_id):
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取用户对象
    user = User.query.get(user_id)
    if not user:
        return redirect('/admin/users')
    # 获取表单数据
    username = request.form['username']
    email = request.form['email']
    role_id = request.form['role_id']
    # 更新用户信息
    user.username = username
    user.email = email
    user.role_id = role_id
    # 如果密码不为空，则更新密码
    password = request.form['password']
    if password:
        user.set_password(password)
    # 保存用户到数据库
    db.session.commit()
    # 重定向到用户管理页面
    return redirect('/admin/users')

@main_blueprint.route('/admin/users/delete/<int:user_id>')
def admin_users_delete(user_id):
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取用户对象
    user = User.query.get(user_id)
    if user:
        # 删除用户
        db.session.delete(user)
        db.session.commit()
    # 重定向到用户管理页面
    return redirect('/admin/users')

@main_blueprint.route('/admin/roles')
def admin_roles():
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取所有角色
    roles = Role.query.all()
    # 返回角色管理页面
    return render_template('admin_roles.html', roles=roles)

@main_blueprint.route('/admin/roles/add', methods=['POST'])
def admin_roles_add():
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取表单数据
    name = request.form['name']
    description = request.form['description']
    # 创建角色对象
    role = Role(name=name, description=description)
    # 保存角色到数据库
    db.session.add(role)
    db.session.commit()
    # 重定向到角色管理页面
    return redirect('/admin/roles')

@main_blueprint.route('/admin/roles/edit/<int:role_id>', methods=['POST'])
def admin_roles_edit(role_id):
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取角色对象
    role = Role.query.get(role_id)
    if not role:
        return redirect('/admin/roles')
    # 获取表单数据
    name = request.form['name']
    description = request.form['description']
    # 更新角色信息
    role.name = name
    role.description = description
    # 保存角色到数据库
    db.session.commit()
    # 重定向到角色管理页面
    return redirect('/admin/roles')

@main_blueprint.route('/admin/roles/delete/<int:role_id>')
def admin_roles_delete(role_id):
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取角色对象
    role = Role.query.get(role_id)
    if role:
        # 删除角色
        db.session.delete(role)
        db.session.commit()
    # 重定向到角色管理页面
    return redirect('/admin/roles')

@main_blueprint.route('/admin/settings')
def admin_settings():
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取系统设置，如果没有则创建默认设置
    setting = SystemSetting.query.first()
    if not setting:
        setting = SystemSetting()
        db.session.add(setting)
        db.session.commit()
    # 返回系统设置页面
    return render_template('admin_settings.html', setting=setting)

@main_blueprint.route('/admin/scraper')
def admin_scraper():
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 返回数据抓取页面
    return render_template('admin_scraper.html')

@main_blueprint.route('/admin/scraper/run', methods=['POST'])
def admin_scraper_run():
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取表单数据
    keyword = request.form['keyword']
    max_pages = int(request.form['max_pages'])
    # 运行数据抓取
    scraper = BaiduNewsScraper()
    news_list = scraper.scrape_news(keyword, max_pages)
    # 返回数据抓取结果页面
    return render_template('admin_scraper.html', news_list=news_list, keyword=keyword, max_pages=max_pages)

@main_blueprint.route('/admin/settings/save', methods=['POST'])
def admin_settings_save():
    # 检查用户是否登录
    if 'user_id' not in session:
        return redirect('/login')
    # 检查用户是否为管理员角色
    if session['role'] != '管理员':
        return redirect('/')
    # 获取系统设置
    setting = SystemSetting.query.first()
    if not setting:
        setting = SystemSetting()
    # 获取表单数据
    app_name = request.form['app_name']
    logo_url = request.form['logo_url']
    # 更新系统设置
    setting.app_name = app_name
    setting.logo_url = logo_url
    # 保存系统设置到数据库
    db.session.add(setting)
    db.session.commit()
    # 重定向到系统设置页面
    return redirect('/admin/settings')

@main_blueprint.route('/logout')
def logout():
    # 清除用户的会话数据
    session.clear()
    # 将用户重定向到登录页面
    return redirect('/login')

@main_blueprint.route('/hello')
def hello():
    return 'Hello, Flask!'
