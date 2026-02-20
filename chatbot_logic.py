import json
import os
from datetime import datetime, timedelta
import re

class ChatBotLogic:
    def __init__(self):
        self.data_dir = 'data'
        self.menu_file = os.path.join(self.data_dir, 'menu.json')
        self.reservations_file = os.path.join(self.data_dir, 'reservations.json')
        self.loyalty_file = os.path.join(self.data_dir, 'loyalty.json')
        self.context_file = os.path.join(self.data_dir, 'context.json')
        self.waitlist_file = os.path.join(self.data_dir, 'waitlist.json')
        
        # Ensure data directory exists
        os.makedirs(self.data_dir, exist_ok=True)
        
        # Initialize data files
        self._initialize_data()
        
        # Load compressed menu data
        self.menu_data = self._load_menu()
        self.reservations = self._load_reservations()
        self.loyalty_data = self._load_loyalty()
        self.context = self._load_context()
        self.waitlist = self._load_waitlist()
        
        # Restaurant hours
        self.open_hour = 11
        self.close_hour = 22
    
    def _initialize_data(self):
        """Initialize data files if they don't exist"""
        if not os.path.exists(self.menu_file):
            self._create_sample_menu()
        if not os.path.exists(self.reservations_file):
            self._save_json(self.reservations_file, [])
        if not os.path.exists(self.loyalty_file):
            self._save_json(self.loyalty_file, {})
        if not os.path.exists(self.context_file):
            self._save_json(self.context_file, {})
        if not os.path.exists(self.waitlist_file):
            self._save_json(self.waitlist_file, [])
    
    def _create_sample_menu(self):
        """Create compressed menu data structure"""
        menu = {
            "categories": {
                "appetizers": [0, 1, 2],
                "mains": [3, 4, 5, 6, 7],
                "desserts": [8, 9, 10],
                "drinks": [11, 12, 13, 14]
            },
            "items": [
                {"n": "Samosas", "p": 8, "d": "Crispy fried pastries filled with spiced potatoes and peas", "tags": ["vegetarian"]},
                {"n": "Paneer Tikka", "p": 12, "d": "Grilled cottage cheese cubes marinated in yogurt and spices", "tags": ["vegetarian"]},
                {"n": "Chicken 65", "p": 14, "d": "Spicy deep-fried chicken pieces with curry leaves", "tags": []},
                {"n": "Butter Chicken", "p": 22, "d": "Creamy tomato-based curry with tender chicken pieces", "tags": []},
                {"n": "Lamb Biryani", "p": 28, "d": "Fragrant basmati rice cooked with spiced lamb and herbs", "tags": []},
                {"n": "Dal Makhani", "p": 16, "d": "Creamy black lentils cooked with butter and spices", "tags": ["vegetarian", "vegan"]},
                {"n": "Palak Paneer", "p": 18, "d": "Spinach curry with fresh cottage cheese cubes", "tags": ["vegetarian"]},
                {"n": "Chicken Tikka Masala", "p": 24, "d": "Grilled chicken in rich tomato and cream sauce", "tags": []},
                {"n": "Gulab Jamun", "p": 7, "d": "Sweet milk dumplings soaked in rose-flavored syrup", "tags": ["vegetarian"]},
                {"n": "Kheer", "p": 8, "d": "Traditional rice pudding with cardamom and nuts", "tags": ["vegetarian", "gluten-free"]},
                {"n": "Rasmalai", "p": 9, "d": "Soft cheese patties in sweetened milk", "tags": ["vegetarian", "gluten-free"]},
                {"n": "Mango Lassi", "p": 6, "d": "Sweet yogurt drink with mango pulp", "tags": ["vegetarian", "gluten-free"]},
                {"n": "Masala Chai", "p": 4, "d": "Spiced tea with milk, cardamom, and ginger", "tags": ["vegetarian", "vegan", "gluten-free"]},
                {"n": "Fresh Lime Soda", "p": 5, "d": "Refreshing lime soda with salt and spices", "tags": ["vegetarian", "vegan", "gluten-free"]},
                {"n": "Thandai", "p": 7, "d": "Traditional spiced milk drink with almonds and rose petals", "tags": ["vegetarian", "gluten-free"]}
            ]
        }
        self._save_json(self.menu_file, menu)
    
    def _load_menu(self):
        return self._load_json(self.menu_file)
    
    def _load_reservations(self):
        return self._load_json(self.reservations_file)
    
    def _load_loyalty(self):
        return self._load_json(self.loyalty_file)
    
    def _load_context(self):
        return self._load_json(self.context_file)
    
    def _load_waitlist(self):
        return self._load_json(self.waitlist_file)
    
    def _save_json(self, filepath, data):
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _load_json(self, filepath):
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except:
            return {} if 'loyalty' in filepath or 'context' in filepath else []
    
    def process_message(self, message, user_id):
        """Process user message and return bot response"""
        message_lower = message.lower().strip()
        
        # Update context
        if user_id not in self.context:
            self.context[user_id] = {}
        self.context[user_id]['last_message'] = message
        self.context[user_id]['timestamp'] = datetime.now().isoformat()
        
        # Intent detection
        if any(word in message_lower for word in ['menu', 'food', 'dish', 'eat', 'order']):
            return self._handle_menu_request(message_lower)
        
        elif any(word in message_lower for word in ['book', 'reserve', 'reservation', 'table', 'available']):
            return self._handle_reservation_request(message_lower, user_id)
        
        elif any(word in message_lower for word in ['cancel', 'delete', 'remove']):
            return self._handle_cancel_request(message_lower, user_id)
        
        elif any(word in message_lower for word in ['my reservation', 'view reservation', 'check reservation']):
            return self._handle_view_reservations(user_id)
        
        elif any(word in message_lower for word in ['loyalty', 'points', 'reward', 'discount']):
            return self._handle_loyalty_request(user_id)
        
        elif any(word in message_lower for word in ['waitlist', 'wait list', 'join waitlist']):
            return self._handle_waitlist_request(message_lower, user_id)
        
        elif any(word in message_lower for word in ['hello', 'hi', 'hey', 'greetings']):
            return {
                'text': f"Hello! Welcome to our restaurant. I can help you with:\n• Viewing our menu\n• Making reservations\n• Checking availability\n• Managing your loyalty points\n\nHow can I assist you today?",
                'type': 'text',
                'quick_actions': ['View Menu', 'Book Table', 'Check Availability', 'Loyalty Points']
            }
        
        elif any(word in message_lower for word in ['help', 'what can you do']):
            return {
                'text': "I can help you with:\n\n🍽️ **Menu**: View our menu, filter by dietary preferences\n📅 **Reservations**: Book, view, modify, or cancel reservations\n⏰ **Availability**: Check available time slots\n⭐ **Loyalty**: Check your points and available rewards\n🌤️ **Weather**: Get seating recommendations based on weather\n\nWhat would you like to do?",
                'type': 'text',
                'quick_actions': ['View Menu', 'Book Table', 'My Reservations', 'Loyalty Points']
            }
        
        elif any(word in message_lower for word in ['hours', 'open', 'close', 'time']):
            return {
                'text': f"Our restaurant is open daily from {self.open_hour}:00 AM to {self.close_hour}:00 PM. We accept reservations for lunch and dinner.",
                'type': 'text'
            }
        
        else:
            return {
                'text': "I'm not sure I understand. I can help you with menu, reservations, availability, and loyalty points. Type 'help' for more options or ask me something specific!",
                'type': 'text',
                'quick_actions': ['Help', 'View Menu', 'Book Table']
            }
    
    def _handle_menu_request(self, message):
        """Handle menu-related requests"""
        filters = []
        if 'vegan' in message:
            filters.append('vegan')
        if 'vegetarian' in message:
            filters.append('vegetarian')
        if 'gluten' in message or 'gluten-free' in message:
            filters.append('gluten-free')
        
        menu_data = self.get_menu(filters)
        
        response_text = "Here's our menu:\n\n"
        for category, items in menu_data.items():
            response_text += f"**{category.upper()}**\n"
            for item in items:
                response_text += f"• {item['name']} - ${item['price']}\n {item['description']}\n"
            response_text += "\n"
        
        return {
            'text': response_text,
            'type': 'menu',
            'menu_data': menu_data,
            'filters': filters
        }
    
    def _handle_reservation_request(self, message, user_id):
        """Handle reservation requests"""
        # Extract date, time, party size from message
        date_match = re.search(r'(\d{1,2})[/-](\d{1,2})[/-](\d{4})|today|tomorrow|(\w+day)', message)
        time_match = re.search(r'(\d{1,2}):?(\d{2})?\s*(am|pm|AM|PM)?', message)
        party_match = re.search(r'(\d+)\s*(people|person|guests|guest)', message)
        
        date = None
        time = None
        party_size = None
        
        if date_match:
            if 'today' in message:
                date = datetime.now().strftime('%Y-%m-%d')
            elif 'tomorrow' in message:
                date = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
            else:
                # Try to parse date
                pass
        
        if time_match:
            hour = int(time_match.group(1))
            minute = int(time_match.group(2)) if time_match.group(2) else 0
            period = time_match.group(3) if time_match.group(3) else ''
            if period.lower() == 'pm' and hour != 12:
                hour += 12
            elif period.lower() == 'am' and hour == 12:
                hour = 0
            time = f"{hour:02d}:{minute:02d}"
        
        if party_match:
            party_size = int(party_match.group(1))
        
        if not date or not time or not party_size:
            return {
                'text': "I'd be happy to help you make a reservation! Please provide:\n• Date (e.g., today, tomorrow, or MM/DD/YYYY)\n• Time (e.g., 7:00 PM)\n• Party size (number of guests)\n\nExample: 'Book a table for 4 people tomorrow at 7 PM'",
                'type': 'reservation_form',
                'needs_info': True
            }
        
        # Check availability
        availability = self.check_availability(date, party_size)
        if time not in availability.get('available_times', []):
            suggestions = availability.get('suggestions', [])
            peak_times = availability.get('peak_times', [])
            
            # Check waitlist for this slot
            waitlist_msg = ""
            waitlist_notifications = self.check_waitlist_notifications(date, time)
            if waitlist_notifications:
                waitlist_msg = f"\n\n💡 Note: {len(waitlist_notifications)} people are already on the waitlist for this time."
            
            response_text = f"Sorry, {time} is not available on {date}."
            
            # Warn about peak times
            if time in peak_times:
                response_text += "\n⚠️ This is a peak dining time (lunch/dinner rush), so it's very popular!"
            
            response_text += "\n\nHere are some alternative times:\n" + "\n".join([f"• {t}" for t in suggestions[:5]])
            response_text += "\n\nWould you like to join the waitlist for this time?"
            response_text += waitlist_msg
            
            return {
                'text': response_text,
                'type': 'text',
                'suggestions': suggestions,
                'offer_waitlist': True
            }
        
        # Get weather suggestion
        weather = self.get_weather_suggestion()
        preference = 'outdoor' if weather.get('recommend_outdoor') else 'indoor'
        
        reservation = self.create_reservation(user_id, date, time, party_size, preference)
        
        return {
            'text': f"✅ Reservation confirmed!\n\n📅 Date: {date}\n⏰ Time: {time}\n👥 Party Size: {party_size}\n🪑 Seating: {preference.title()}\n📋 Reservation ID: {reservation['id']}\n\n{weather.get('message', '')}\n\nYou've earned {reservation.get('points_earned', 0)} loyalty points!",
            'type': 'reservation_confirmed',
            'reservation': reservation
        }
    
    def _handle_cancel_request(self, message, user_id):
        """Handle cancellation requests"""
        id_match = re.search(r'#?(\w+)', message)
        if id_match:
            reservation_id = id_match.group(1)
            result = self.cancel_reservation(reservation_id)
            return result
        
        return {
            'text': "To cancel a reservation, please provide the reservation ID. You can also view your reservations by saying 'my reservations'.",
            'type': 'text'
        }
    
    def _handle_view_reservations(self, user_id):
        """Handle view reservations request"""
        reservations = self.get_user_reservations(user_id)
        if not reservations:
            return {
                'text': "You don't have any active reservations. Would you like to make one?",
                'type': 'text',
                'quick_actions': ['Book Table']
            }
        
        response_text = "Your reservations:\n\n"
        for res in reservations:
            response_text += f"📋 ID: {res['id']}\n"
            response_text += f"📅 Date: {res['date']}\n"
            response_text += f"⏰ Time: {res['time']}\n"
            response_text += f"👥 Party: {res['party_size']}\n"
            response_text += f"🪑 Seating: {res['preference'].title()}\n\n"
        
        return {
            'text': response_text,
            'type': 'reservations_list',
            'reservations': reservations
        }
    
    def _handle_loyalty_request(self, user_id):
        """Handle loyalty points request"""
        loyalty_info = self.get_loyalty_info(user_id)
        return {
            'text': loyalty_info.get('message', ''),
            'type': 'loyalty',
            'loyalty_data': loyalty_info
        }
    
    def get_menu(self, filters=None):
        """Get menu with optional filters"""
        if filters is None:
            filters = []
        
        menu = {}
        for category, indices in self.menu_data['categories'].items():
            items = []
            for idx in indices:
                item = self.menu_data['items'][idx]
                if not filters or any(tag in item.get('tags', []) for tag in filters):
                    items.append({
                        'name': item['n'],
                        'price': item['p'],
                        'description': item['d'],
                        'tags': item.get('tags', [])
                    })
            if items:
                menu[category] = items
        
        return menu
    
    def check_availability(self, date, party_size=None):
        """Check availability for a given date"""
        if not date:
            date = datetime.now().strftime('%Y-%m-%d')
        
        # Generate time slots
        available_times = []
        suggestions = []
        peak_times = []
        
        # Peak hours: 12:00-14:00 (lunch rush) and 18:00-20:00 (dinner rush)
        peak_hours = [12, 13, 18, 19]
        
        for hour in range(self.open_hour, self.close_hour):
            for minute in [0, 30]:
                time_str = f"{hour:02d}:{minute:02d}"
                
                # Check if slot is booked
                is_booked = any(
                    r['date'] == date and r['time'] == time_str
                    for r in self.reservations
                    if r.get('status') != 'cancelled'
                )
                
                if not is_booked:
                    available_times.append(time_str)
                    # Detect peak times
                    if hour in peak_hours:
                        peak_times.append(time_str)
                    # Suggest less busy times (early lunch, late dinner)
                    elif hour in [11, 20, 21]:
                        suggestions.append(time_str)
        
        return {
            'date': date,
            'available_times': available_times,
            'suggestions': suggestions[:5] if suggestions else available_times[:5],
            'peak_times': peak_times
        }
    
    def create_reservation(self, user_id, date, time, party_size, preference='indoor'):
        """Create a new reservation"""
        reservation_id = f"RES{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        reservation = {
            'id': reservation_id,
            'user_id': user_id,
            'date': date,
            'time': time,
            'party_size': party_size,
            'preference': preference,
            'status': 'confirmed',
            'created_at': datetime.now().isoformat()
        }
        
        self.reservations.append(reservation)
        self._save_json(self.reservations_file, self.reservations)
        
        # Check waitlist and notify users if slot was on waitlist
        waitlist_notifications = self.check_waitlist_notifications(date, time)
        for entry in waitlist_notifications:
            entry['notified'] = True
        if waitlist_notifications:
            self._save_json(self.waitlist_file, self.waitlist)
        
        # Award loyalty points
        points_earned = party_size * 10  # 10 points per guest
        self._update_loyalty(user_id, points_earned)
        reservation['points_earned'] = points_earned
        
        return reservation
    
    def get_user_reservations(self, user_id):
        """Get all reservations for a user"""
        return [
            r for r in self.reservations
            if r['user_id'] == user_id and r.get('status') != 'cancelled'
        ]
    
    def cancel_reservation(self, reservation_id):
        """Cancel a reservation"""
        for reservation in self.reservations:
            if reservation['id'] == reservation_id:
                reservation['status'] = 'cancelled'
                self._save_json(self.reservations_file, self.reservations)
                return {
                    'text': f"Reservation {reservation_id} has been cancelled.",
                    'type': 'text',
                    'success': True
                }
        
        return {
            'text': f"Reservation {reservation_id} not found.",
            'type': 'text',
            'success': False
        }
    
    def get_loyalty_info(self, user_id):
        """Get loyalty points information"""
        if user_id not in self.loyalty_data:
            self.loyalty_data[user_id] = {'points': 0, 'total_spent': 0}
        
        points = self.loyalty_data[user_id]['points']
        next_reward = 100 - (points % 100)
        
        rewards = []
        if points >= 100:
            rewards.append("10% discount on your next meal")
        if points >= 200:
            rewards.append("Free dessert")
        if points >= 500:
            rewards.append("Free appetizer")
        
        message = f"⭐ **Your Loyalty Points: {points}**\n\n"
        message += f"Points until next reward: {next_reward}\n\n"
        
        if rewards:
            message += "Available Rewards:\n" + "\n".join([f"• {r}" for r in rewards])
        else:
            message += f"Earn {next_reward} more points to unlock your first reward!"
        
        return {
            'points': points,
            'next_reward': next_reward,
            'rewards': rewards,
            'message': message
        }
    
    def _update_loyalty(self, user_id, points):
        """Update loyalty points"""
        if user_id not in self.loyalty_data:
            self.loyalty_data[user_id] = {'points': 0, 'total_spent': 0}
        
        self.loyalty_data[user_id]['points'] += points
        self._save_json(self.loyalty_file, self.loyalty_data)
    
    def get_weather_suggestion(self):
        """Get weather-based seating recommendation"""
        # Simulate weather API call (in production, use real API)
        # For demo, we'll use a simple logic based on time of day
        current_hour = datetime.now().hour
        
        # Simulate: good weather during day, might rain in evening
        recommend_outdoor = 11 <= current_hour <= 17
        
        if recommend_outdoor:
            return {
                'recommend_outdoor': True,
                'message': '🌤️ Great weather today! I recommend outdoor seating for a pleasant dining experience.',
                'temperature': '72°F',
                'condition': 'Sunny'
            }
        else:
            return {
                'recommend_outdoor': False,
                'message': '🌙 Indoor seating is recommended for this time. Cozy and comfortable!',
                'temperature': '68°F',
                'condition': 'Evening'
            }
    
    def add_to_waitlist(self, user_id, date, time, party_size):
        """Add user to waitlist for a specific date/time"""
        waitlist_entry = {
            'user_id': user_id,
            'date': date,
            'time': time,
            'party_size': party_size,
            'added_at': datetime.now().isoformat(),
            'notified': False
        }
        
        # Check if already on waitlist
        existing = any(
            w['user_id'] == user_id and w['date'] == date and w['time'] == time
            for w in self.waitlist
        )
        
        if existing:
            return {
                'text': f"You're already on the waitlist for {date} at {time}.",
                'type': 'text',
                'success': False
            }
        
        self.waitlist.append(waitlist_entry)
        self._save_json(self.waitlist_file, self.waitlist)
        
        return {
            'text': f"✅ Added to waitlist for {date} at {time}. We'll notify you if a table becomes available!",
            'type': 'text',
            'success': True
        }
    
    def check_waitlist_notifications(self, date, time):
        """Check if anyone on waitlist should be notified of availability"""
        notifications = []
        for entry in self.waitlist:
            if entry['date'] == date and entry['time'] == time and not entry['notified']:
                notifications.append(entry)
        return notifications
    
    def _handle_waitlist_request(self, message, user_id):
        """Handle waitlist requests"""
        # Extract date, time, party size from message
        date_match = re.search(r'(\d{1,2})[/-](\d{1,2})[/-](\d{4})|today|tomorrow', message)
        time_match = re.search(r'(\d{1,2}):?(\d{2})?\s*(am|pm|AM|PM)?', message)
        party_match = re.search(r'(\d+)\s*(people|person|guests|guest)', message)
        
        date = None
        time = None
        party_size = None
        
        if date_match:
            if 'today' in message:
                date = datetime.now().strftime('%Y-%m-%d')
            elif 'tomorrow' in message:
                date = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        
        if time_match:
            hour = int(time_match.group(1))
            minute = int(time_match.group(2)) if time_match.group(2) else 0
            period = time_match.group(3) if time_match.group(3) else ''
            if period.lower() == 'pm' and hour != 12:
                hour += 12
            elif period.lower() == 'am' and hour == 12:
                hour = 0
            time = f"{hour:02d}:{minute:02d}"
        
        if party_match:
            party_size = int(party_match.group(1))
        
        if not date or not time or not party_size:
            return {
                'text': "To join the waitlist, please provide:\n• Date (e.g., today, tomorrow, or YYYY-MM-DD)\n• Time (e.g., 7:00 PM)\n• Party size (number of guests)\n\nExample: 'Join waitlist for tomorrow at 7 PM for 4 people'",
                'type': 'text'
            }
        
        # Check if slot is actually booked
        availability = self.check_availability(date, party_size)
        if time in availability.get('available_times', []):
            return {
                'text': f"Good news! {time} on {date} is actually available. Would you like to make a reservation instead?",
                'type': 'text'
            }
        
        return self.add_to_waitlist(user_id, date, time, party_size)
