# Student Feedback Form

A simple web application built using Flask that allows students to submit feedback through a validated form.

## Features
- Collects student name, email, feedback category and message.
- Form validation using WTForms validators.
- CSRF protection using Flask-WTF.
- Bootstrap-styled form using Bootstrap-Flask.
- Displays a success page after successful submission.
- Uses Jinja2 template inheritance to maintain a common layout.

## Technologies Used
- Python
- Flask
- Flask-WTF and WTForms
- Bootstrap 5
- Bootstrap-Flask
- HTML and Jinja2

## Concepts Practised
- Creating forms using Flask-WTF.
- Applying validators such as `DataRequired()`, `Email()` and `Length()`.
- Using `validate_on_submit()` to validate submitted forms.
- Handling form data in Flask.
- Jinja2 template inheritance using `base.html`.
- Rendering Bootstrap-styled forms using `render_form()`.

## Project Structure

student_feedback/
│
├── main.py
├── forms.py
│
└── templates/
    ├── base.html
    ├── index.html
    └── success.html
 Submitted feedback is displayed on the success page but is not stored in a database.
