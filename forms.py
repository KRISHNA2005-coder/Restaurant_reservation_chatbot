from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, IntegerField, SelectField, DateField, TimeField
from wtforms.validators import DataRequired, Email, Length, EqualTo, NumberRange, Optional
from wtforms.widgets import TextArea

class LoginForm(FlaskForm):
    """Login form"""
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=20)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])


class SignupForm(FlaskForm):
    """Signup form"""
    username = StringField('Username', validators=[
        DataRequired(), 
        Length(min=3, max=20, message='Username must be between 3 and 20 characters')
    ])
    email = StringField('Email', validators=[
        Optional(), 
        Email(message='Invalid email address')
    ])
    password = PasswordField('Password', validators=[
        DataRequired(), 
        Length(min=6, message='Password must be at least 6 characters')
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(), 
        EqualTo('password', message='Passwords must match')
    ])


class ReservationForm(FlaskForm):
    """Reservation form"""
    date = StringField('Date', validators=[DataRequired()])
    time = SelectField('Time', validators=[DataRequired()], choices=[])
    party_size = IntegerField('Party Size', validators=[
        DataRequired(), 
        NumberRange(min=1, max=20, message='Party size must be between 1 and 20')
    ])
    preference = SelectField('Seating Preference', 
        choices=[('indoor', 'Indoor'), ('outdoor', 'Outdoor')],
        validators=[DataRequired()]
    )
