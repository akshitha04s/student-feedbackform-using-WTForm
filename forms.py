
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length


class FeedbackForm(FlaskForm):

    name = StringField(
        "Your Name",
        validators=[DataRequired(), Length(min=2, max=50)]
    )

    email = StringField(
        "Email Address",
        validators=[DataRequired(), Email()]
    )

    category = SelectField(
        "Feedback Category",
        choices=[
            ("website", "Website"),
            ("course", "Course"),
            ("other", "Other")
        ],
        validators=[DataRequired()]
    )

    message = TextAreaField(
        "Your Feedback",
        validators=[DataRequired(), Length(min=10, max=500)]
    )

    submit = SubmitField("Submit Feedback")
