from flask_wtf import Form
from wtforms import StringField, SubmitField

class SearchForm(Form):
    """Search Form for searching purpose"""
    
    keyword = StringField("Input keyword")
    submit = SubmitField("Search")