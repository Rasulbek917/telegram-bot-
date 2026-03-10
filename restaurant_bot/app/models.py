from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    login = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # admin, cashier, chef, waiter

    def __repr__(self):
        return f'<User {self.login}>'

class MenuItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    description = db.Column(db.String(255))
    image_url = db.Column(db.String(255))

    def __repr__(self):
        return f'<MenuItem {self.name}>'

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    item_id = db.Column(db.Integer, db.ForeignKey('menu_item.id'), nullable=False)
    quantity = db.Column(db.Integer, default=1)
    status = db.Column(db.String(20), default='pending')  # pending, confirmed, cooking, ready, delivered
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    waiter_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    item = db.relationship('MenuItem', backref='orders')
    waiter = db.relationship('User', backref='orders_taken')

    def __repr__(self):
        return f'<Order {self.id} - {self.status}>'
