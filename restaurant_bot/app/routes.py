from flask import render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from . import login_manager, db, socketio
from .models import User, MenuItem, Order
from flask_socketio import emit

# Authentication Routes
@login_manager.request_loader
def request_loader(request):
    # This can be used for API token auth if needed later
    return None

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@login_manager.unauthorized_handler
def unauthorized():
    return redirect(url_for('login'))

@socketio.on('connect')
def handle_connect():
    print(f"Client connected: {current_user}")

# Main Routes
@login_manager.request_loader
def load_user_from_request(request):
    return None

def register_routes(app):
    @app.route('/')
    @login_required
    def index():
        if current_user.role == 'admin':
            return redirect(url_for('admin'))
        elif current_user.role == 'cashier':
            return redirect(url_for('cashier'))
        elif current_user.role == 'chef':
            return redirect(url_for('chef'))
        elif current_user.role == 'waiter':
            return redirect(url_for('waiter'))
        return redirect(url_for('login'))

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            login_val = request.form.get('login')
            password = request.form.get('password')
            user = User.query.filter_by(login=login_val).first()
            if user and user.password == password: # In production, use hashed passwords!
                login_user(user)
                return redirect(url_for('index'))
            flash('Invalid login or password')
        return render_template('login.html')

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        return redirect(url_for('login'))

    @app.route('/admin')
    @login_required
    def admin():
        if current_user.role != 'admin':
            return redirect(url_for('index'))
        users = User.query.all()
        menu_items = MenuItem.query.all()
        return render_template('admin.html', users=users, menu_items=menu_items)

    @app.route('/cashier')
    @login_required
    def cashier():
        if current_user.role != 'cashier' and current_user.role != 'admin':
            return redirect(url_for('index'))
        orders = Order.query.filter_by(status='pending').all()
        return render_template('dashboard.html', orders=orders, title="Cashier Panel")

    @app.route('/chef')
    @login_required
    def chef():
        if current_user.role != 'chef' and current_user.role != 'admin':
            return redirect(url_for('index'))
        orders = Order.query.filter(Order.status.in_(['confirmed', 'cooking'])).all()
        return render_template('dashboard.html', orders=orders, title="Chef Panel")

    @app.route('/waiter')
    @login_required
    def waiter():
        if current_user.role != 'waiter' and current_user.role != 'admin':
            return redirect(url_for('index'))
        menu_items = MenuItem.query.all()
        return render_template('order.html', menu_items=menu_items)

    @app.route('/add_order', methods=['POST'])
    @login_required
    def add_order():
        if current_user.role != 'waiter' and current_user.role != 'admin':
            return {"error": "Unauthorized"}, 403
        data = request.json
        new_order = Order(
            item_id=data['item_id'],
            quantity=data['quantity'],
            waiter_id=current_user.id
        )
        db.session.add(new_order)
        db.session.commit()
        
        # Notify cashier via SocketIO
        socketio.emit('new_order', {
            'id': new_order.id,
            'item': new_order.item.name,
            'quantity': new_order.quantity,
            'waiter': current_user.name
        }, room='cashier_group')
        
        return {"status": "success", "order_id": new_order.id}

# Note: In create_app, we will call register_routes
