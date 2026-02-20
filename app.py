from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import Config
from models import db, User, Reservation, MenuItem
from forms import LoginForm, SignupForm, ReservationForm
from chatbot_logic import ChatBotLogic
from datetime import datetime, timedelta, date
import os

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'

# Initialize chatbot logic
chatbot = ChatBotLogic()

@login_manager.user_loader
def load_user(user_id):
    """Load user for Flask-Login"""
    return User.query.get(int(user_id))


def init_database():
    """Initialize database and create tables"""
    with app.app_context():
        db.create_all()
        
        # Populate menu if empty
        if MenuItem.query.count() == 0:
            populate_menu()
        print("✅ Database initialized!")


def populate_menu():
    """Populate menu with Indian dishes"""
    menu_items = [
        # Starters
        MenuItem(name="Samosas", category="Starters", price=8.00, 
                description="Crispy fried pastries filled with spiced potatoes and peas", tags="vegetarian"),
        MenuItem(name="Paneer Tikka", category="Starters", price=12.00,
                description="Grilled cottage cheese cubes marinated in yogurt and spices", tags="vegetarian"),
        MenuItem(name="Chicken 65", category="Starters", price=14.00,
                description="Spicy deep-fried chicken pieces with curry leaves", tags=""),
        MenuItem(name="Aloo Tikki", category="Starters", price=9.00,
                description="Spiced potato patties served with chutneys", tags="vegetarian"),
        MenuItem(name="Tandoori Chicken", category="Starters", price=16.00,
                description="Marinated chicken cooked in clay oven", tags=""),
        MenuItem(name="Vegetable Pakora", category="Starters", price=10.00,
                description="Mixed vegetables dipped in chickpea batter and fried", tags="vegetarian"),
        
        # Main Course - Vegetarian
        MenuItem(name="Dal Makhani", category="Main Course", price=16.00,
                description="Creamy black lentils cooked with butter and spices", tags="vegetarian,vegan"),
        MenuItem(name="Palak Paneer", category="Main Course", price=18.00,
                description="Spinach curry with fresh cottage cheese cubes", tags="vegetarian"),
        MenuItem(name="Chana Masala", category="Main Course", price=15.00,
                description="Spiced chickpeas in tangy tomato gravy", tags="vegetarian,vegan"),
        MenuItem(name="Baingan Bharta", category="Main Course", price=17.00,
                description="Roasted eggplant mashed and cooked with spices", tags="vegetarian,vegan"),
        MenuItem(name="Aloo Gobi", category="Main Course", price=14.00,
                description="Potatoes and cauliflower cooked with Indian spices", tags="vegetarian,vegan"),
        MenuItem(name="Paneer Butter Masala", category="Main Course", price=20.00,
                description="Cottage cheese in rich tomato and cream sauce", tags="vegetarian"),
        
        # Main Course - Non-Vegetarian
        MenuItem(name="Butter Chicken", category="Main Course", price=22.00,
                description="Creamy tomato-based curry with tender chicken pieces", tags=""),
        MenuItem(name="Chicken Tikka Masala", category="Main Course", price=24.00,
                description="Grilled chicken in rich tomato and cream sauce", tags=""),
        MenuItem(name="Lamb Biryani", category="Main Course", price=28.00,
                description="Fragrant basmati rice cooked with spiced lamb and herbs", tags=""),
        MenuItem(name="Goat Curry", category="Main Course", price=26.00,
                description="Tender goat meat in spicy curry sauce", tags=""),
        MenuItem(name="Fish Curry", category="Main Course", price=25.00,
                description="Fresh fish cooked in coconut and tamarind gravy", tags=""),
        MenuItem(name="Chicken Biryani", category="Main Course", price=23.00,
                description="Aromatic basmati rice with spiced chicken", tags=""),
        
        # Breads & Rice
        MenuItem(name="Garlic Naan", category="Breads & Rice", price=5.00,
                description="Leavened bread with garlic and butter", tags="vegetarian"),
        MenuItem(name="Butter Naan", category="Breads & Rice", price=4.00,
                description="Soft bread brushed with butter", tags="vegetarian"),
        MenuItem(name="Roti", category="Breads & Rice", price=3.00,
                description="Whole wheat flatbread", tags="vegetarian,vegan"),
        MenuItem(name="Basmati Rice", category="Breads & Rice", price=4.00,
                description="Fragrant long-grain rice", tags="vegetarian,vegan,gluten-free"),
        MenuItem(name="Jeera Rice", category="Breads & Rice", price=5.00,
                description="Basmati rice tempered with cumin seeds", tags="vegetarian,vegan,gluten-free"),
        
        # Desserts
        MenuItem(name="Gulab Jamun", category="Desserts", price=7.00,
                description="Sweet milk dumplings soaked in rose-flavored syrup", tags="vegetarian"),
        MenuItem(name="Kheer", category="Desserts", price=8.00,
                description="Traditional rice pudding with cardamom and nuts", tags="vegetarian,gluten-free"),
        MenuItem(name="Rasmalai", category="Desserts", price=9.00,
                description="Soft cheese patties in sweetened milk", tags="vegetarian,gluten-free"),
        MenuItem(name="Kulfi", category="Desserts", price=6.00,
                description="Traditional Indian ice cream with pistachios", tags="vegetarian"),
        MenuItem(name="Gajar Halwa", category="Desserts", price=8.00,
                description="Carrot pudding with milk and nuts", tags="vegetarian"),
        
        # Drinks
        MenuItem(name="Mango Lassi", category="Drinks", price=6.00,
                description="Sweet yogurt drink with mango pulp", tags="vegetarian,gluten-free"),
        MenuItem(name="Masala Chai", category="Drinks", price=4.00,
                description="Spiced tea with milk, cardamom, and ginger", tags="vegetarian,vegan,gluten-free"),
        MenuItem(name="Fresh Lime Soda", category="Drinks", price=5.00,
                description="Refreshing lime soda with salt and spices", tags="vegetarian,vegan,gluten-free"),
        MenuItem(name="Thandai", category="Drinks", price=7.00,
                description="Traditional spiced milk drink with almonds and rose petals", tags="vegetarian,gluten-free"),
        MenuItem(name="Sweet Lassi", category="Drinks", price=5.00,
                description="Sweetened yogurt drink", tags="vegetarian,gluten-free"),
        MenuItem(name="Jal Jeera", category="Drinks", price=4.00,
                description="Spiced cumin water - refreshing drink", tags="vegetarian,vegan,gluten-free"),
    ]
    
    for item in menu_items:
        db.session.add(item)
    db.session.commit()


# Routes
@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=True)
            flash('Welcome back!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html', form=form)


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """Signup page"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = SignupForm()
    if form.validate_on_submit():
        # Check if username exists
        if User.query.filter_by(username=form.username.data).first():
            flash('Username already exists', 'error')
            return render_template('signup.html', form=form)
        
        # Check if email exists (if provided)
        if form.email.data and User.query.filter_by(email=form.email.data).first():
            flash('Email already registered', 'error')
            return render_template('signup.html', form=form)
        
        # Create new user
        user = User(
            username=form.username.data,
            email=form.email.data if form.email.data else None
        )
        user.set_password(form.password.data)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Account created successfully! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('signup.html', form=form)


@app.route('/logout')
@login_required
def logout():
    """Logout"""
    logout_user()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    reservations = Reservation.query.filter_by(user_id=current_user.id, status='confirmed').order_by(Reservation.date.desc()).limit(5).all()
    return render_template('dashboard.html', reservations=reservations, user=current_user)


@app.route('/menu')
def menu():
    """Menu page"""
    category = request.args.get('category', 'all')
    filter_tag = request.args.get('filter', '')
    
    query = MenuItem.query.filter_by(is_available=True)
    
    if category != 'all':
        query = query.filter_by(category=category)
    
    if filter_tag:
        query = query.filter(MenuItem.tags.contains(filter_tag))
    
    items = query.all()
    
    # Group by category
    menu_by_category = {}
    for item in items:
        if item.category not in menu_by_category:
            menu_by_category[item.category] = []
        menu_by_category[item.category].append(item)
    
    categories = db.session.query(MenuItem.category).distinct().all()
    categories = [c[0] for c in categories]
    
    return render_template('menu.html', menu_by_category=menu_by_category, categories=categories, current_category=category, current_filter=filter_tag)


@app.route('/reservation', methods=['GET', 'POST'])
@login_required
def reservation():
    """Make reservation"""
    form = ReservationForm()
    
    # Populate time choices
    available_times = generate_time_slots()
    form.time.choices = [(t, t) for t in available_times]
    
    # Set minimum date for template
    min_date = date.today().strftime('%Y-%m-%d')
    
    if form.validate_on_submit():
        # Check availability
        existing = Reservation.query.filter_by(
            date=form.date.data,
            time=form.time.data,
            status='confirmed'
        ).first()
        
        if existing:
            flash('This time slot is already booked. Please choose another time.', 'error')
            return render_template('reservation.html', form=form)
        
        # Create reservation
        reservation_id = f"RES{datetime.now().strftime('%Y%m%d%H%M%S')}"
        reservation = Reservation(
            reservation_id=reservation_id,
            user_id=current_user.id,
            date=form.date.data,
            time=form.time.data,
            party_size=form.party_size.data,
            preference=form.preference.data
        )
        
        db.session.add(reservation)
        
        # Update loyalty points
        points_earned = form.party_size.data * 10
        current_user.loyalty_points += points_earned
        
        db.session.commit()
        
        flash(f'Reservation confirmed! Reservation ID: {reservation_id}. You earned {points_earned} loyalty points!', 'success')
        return redirect(url_for('my_reservations'))
    
    return render_template('reservation.html', form=form, min_date=min_date)


@app.route('/my-reservations')
@login_required
def my_reservations():
    """View user reservations"""
    reservations = Reservation.query.filter_by(user_id=current_user.id).order_by(Reservation.date.desc(), Reservation.time.desc()).all()
    return render_template('my_reservations.html', reservations=reservations)


@app.route('/cancel-reservation/<reservation_id>')
@login_required
def cancel_reservation(reservation_id):
    """Cancel a reservation"""
    reservation = Reservation.query.filter_by(reservation_id=reservation_id, user_id=current_user.id).first()
    
    if reservation:
        reservation.status = 'cancelled'
        db.session.commit()
        flash('Reservation cancelled successfully', 'success')
    else:
        flash('Reservation not found', 'error')
    
    return redirect(url_for('my_reservations'))


@app.route('/chatbot', methods=['GET', 'POST'])
@login_required
def chatbot_page():
    """Chatbot page"""
    if request.method == 'POST':
        message = request.json.get('message', '')
        response = chatbot.process_message(message, str(current_user.id))
        return jsonify(response)
    
    return render_template('chatbot.html')


@app.route('/loyalty')
@login_required
def loyalty():
    """Loyalty points page"""
    points = current_user.loyalty_points
    rewards = []
    
    if points >= 100:
        rewards.append("10% discount on your next meal")
    if points >= 200:
        rewards.append("Free dessert")
    if points >= 500:
        rewards.append("Free appetizer")
    
    next_reward = 100 - (points % 100) if points < 100 else 0
    
    return render_template('loyalty.html', points=points, rewards=rewards, next_reward=next_reward)


def generate_time_slots():
    """Generate available time slots"""
    slots = []
    for hour in range(11, 22):
        for minute in [0, 30]:
            time_str = f"{hour:02d}:{minute:02d}"
            slots.append(time_str)
    return slots


if __name__ == '__main__':
    # Initialize database on first run
    init_database()
    
    # Run app
    app.run(debug=True, host='0.0.0.0', port=5000)
