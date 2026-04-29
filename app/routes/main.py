from flask import Blueprint, render_template, request
from app.models.recipe import get_all_recipes
from app.models.category import get_all_categories

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """
    顯示所有食譜列表，支援關鍵字搜尋。
    """
    query = request.args.get('q', '')
    recipes = get_all_recipes(query)
    categories = get_all_categories()
    return render_template('index.html', recipes=recipes, categories=categories, query=query)
