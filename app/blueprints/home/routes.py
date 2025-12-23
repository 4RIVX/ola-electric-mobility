from flask import Blueprint

home = Blueprint("home", __name__)

@home.route("/")
def index():
    return "OLA ELECTRIC PLATFORM HOME PAGE"
