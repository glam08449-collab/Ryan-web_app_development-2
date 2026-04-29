from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models.recipe import (
    get_recipe_by_id, create_recipe, update_recipe, delete_recipe, toggle_favorite
)
from app.models.category import get_all_categories

recipe_bp = Blueprint('recipe', __name__, url_prefix='/recipe')

@recipe_bp.route('/<int:id>')
def detail(id):
    """
    顯示特定食譜的詳細資訊。
    """
    recipe = get_recipe_by_id(id)
    if not recipe:
        flash('找不到該食譜。', 'danger')
        return redirect(url_for('main.index'))
    return render_template('recipe_detail.html', recipe=recipe)

@recipe_bp.route('/add', methods=['GET', 'POST'])
def add():
    """
    新增食譜。
    """
    if request.method == 'POST':
        title = request.form.get('title')
        if not title:
            flash('標題為必填項目。', 'warning')
            return redirect(url_for('recipe.add'))
        
        # 整理材料與步驟
        ingredients = []
        ing_names = request.form.getlist('ing_name[]')
        ing_amounts = request.form.getlist('ing_amount[]')
        for name, amount in zip(ing_names, ing_amounts):
            if name.strip():
                ingredients.append({'name': name, 'amount': amount})
                
        steps = []
        step_instructions = request.form.getlist('step_instruction[]')
        for instr in step_instructions:
            if instr.strip():
                steps.append({'instruction': instr})
        
        data = {
            'title': title,
            'description': request.form.get('description'),
            'image_url': request.form.get('image_url'),
            'category_id': request.form.get('category_id'),
            'ingredients': ingredients,
            'steps': steps
        }
        
        try:
            recipe_id = create_recipe(data)
            flash('食譜已成功新增！', 'success')
            return redirect(url_for('recipe.detail', id=recipe_id))
        except Exception as e:
            flash(f'新增失敗: {str(e)}', 'danger')
            
    categories = get_all_categories()
    return render_template('recipe_form.html', categories=categories, recipe=None)

@recipe_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """
    編輯食譜。
    """
    recipe = get_recipe_by_id(id)
    if not recipe:
        flash('找不到該食譜。', 'danger')
        return redirect(url_for('main.index'))
        
    if request.method == 'POST':
        title = request.form.get('title')
        if not title:
            flash('標題為必填項目。', 'warning')
            return redirect(url_for('recipe.edit', id=id))
            
        ingredients = []
        ing_names = request.form.getlist('ing_name[]')
        ing_amounts = request.form.getlist('ing_amount[]')
        for name, amount in zip(ing_names, ing_amounts):
            if name.strip():
                ingredients.append({'name': name, 'amount': amount})
                
        steps = []
        step_instructions = request.form.getlist('step_instruction[]')
        for instr in step_instructions:
            if instr.strip():
                steps.append({'instruction': instr})
                
        data = {
            'title': title,
            'description': request.form.get('description'),
            'image_url': request.form.get('image_url'),
            'category_id': request.form.get('category_id'),
            'ingredients': ingredients,
            'steps': steps
        }
        
        try:
            update_recipe(id, data)
            flash('食譜已更新！', 'success')
            return redirect(url_for('recipe.detail', id=id))
        except Exception as e:
            flash(f'更新失敗: {str(e)}', 'danger')
            
    categories = get_all_categories()
    return render_template('recipe_form.html', categories=categories, recipe=recipe)

@recipe_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """
    刪除食譜。
    """
    delete_recipe(id)
    flash('食譜已刪除。', 'info')
    return redirect(url_for('main.index'))

@recipe_bp.route('/toggle-favorite/<int:id>', methods=['POST'])
def toggle_fav(id):
    """
    切換收藏狀態。
    """
    toggle_favorite(id)
    return redirect(request.referrer or url_for('recipe.detail', id=id))
