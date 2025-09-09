from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField, TextAreaField, EmailField, PasswordField, SelectField
from wtforms.validators import DataRequired, Length, EqualTo




class RegisterForm(FlaskForm):
    username = StringField("Full-Name", validators=[DataRequired()])
    email = EmailField("Email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    confirm_password = PasswordField("Confirm-Password", validators=[DataRequired(), EqualTo("password", message="Password Will Same")])
    role = SelectField("Role",choices=[('provider', 'Provider'), ('client', 'Client')],  validators=[DataRequired()])
    submit = SubmitField("Register")




class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])

    submit = SubmitField("Login")



