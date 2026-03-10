from app import create_app, db
from app.models import User, MenuItem

app = create_app()

with app.app_context():
    print("Database seeding started...")
    
    # Check if cashier exists
    if not User.query.filter_by(login='cashier').first():
        cashier = User(name='Sarah Cashier', login='cashier', password='123', role='cashier')
        db.session.add(cashier)
        print("Cashier created.")

    # Check if chef exists
    if not User.query.filter_by(login='chef').first():
        chef = User(name='Gordon Chef', login='chef', password='123', role='chef')
        db.session.add(chef)
        print("Chef created.")
        
    # Check if waiter exists
    if not User.query.filter_by(login='waiter').first():
        waiter = User(name='John Waiter', login='waiter', password='123', role='waiter')
        db.session.add(waiter)
        print("Waiter created.")

    # Add sample menu items
    if MenuItem.query.count() == 0:
        burgers = [
            MenuItem(name='Classic Gaburger', price=10),
            MenuItem(name='Double Cheese Gaburger', price=14),
            MenuItem(name='Spicy Jalapeno Gaburger', price=12),
            MenuItem(name='French Fries', price=4),
            MenuItem(name='Coca Cola', price=3),
            MenuItem(name='Vanilla Milkshake', price=5)
        ]
        db.session.bulk_save_objects(burgers)
        print("Menu items created.")

    db.session.commit()
    print("Database seeding finished!")
