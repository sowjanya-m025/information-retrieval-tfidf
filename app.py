pip install flask flask-wtf from flask import Flask, render_template, request
from forms import SearchForm
from tfidf.calculate_tfidf import get_result
import math

app = Flask(__name__)
app.secret_key = "dev"


@app.route("/")
def index():
    form = SearchForm()
    return render_template("index.html", form=form)


@app.route("/search")
def search():
    form = SearchForm()
    query = request.args.get("keyword", "")

    page = request.args.get("page", 1, type=int)

    data = get_result(query)

    pagination_size = 5
    data_length = len(data)

    start = (page - 1) * pagination_size
    end = min(page * pagination_size, data_length)

    total = math.ceil(data_length / pagination_size)

    return render_template(
        "search.html",
        form=form,
        data=data,
        keyword=query,
        page=page,
        start=start,
        end=end,
        total=total
    )


if __name__ == "__main__":
    app.run(debug=True)