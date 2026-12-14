
from flask import Flask, render_template
from flask_bootstrap import Bootstrap5
from forms import FeedbackForm
import os

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "dev-only-change-this-key"
)

bootstrap = Bootstrap5(app)


@app.route("/", methods=["GET", "POST"])
def home():

    form = FeedbackForm()

    if form.validate_on_submit():

        feedback = {
            "name": form.name.data,
            "email": form.email.data,
            "category": form.category.data,
            "message": form.message.data
        }

        return render_template("success.html", feedback=feedback)

    return render_template("index.html", form=form)


if __name__ == "__main__":
    app.run(debug=True)
