from flask import render_template, Blueprint

web_bp  = Blueprint('web', __name__, template_folder="templates")


@web_bp.route('/')
def base():
    return render_template('base.html')


@web_bp.route('/index')
def index():
    return render_template('index.html')