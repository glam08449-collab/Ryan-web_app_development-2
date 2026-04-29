import sqlite3
import os

DATABASE = os.path.join('instance', 'database.db')

def get_db_connection():
    """
    建立資料庫連線並設定 row_factory。
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def get_all_recipes(query=None):
    """
    取得所有食譜，支援關鍵字搜尋。
    """
    conn = get_db_connection()
    if query:
        recipes = conn.execute(
            'SELECT * FROM recipes WHERE title LIKE ? ORDER BY created_at DESC',
            ('%' + query + '%',)
        ).fetchall()
    else:
        recipes = conn.execute('SELECT * FROM recipes ORDER BY created_at DESC').fetchall()
    conn.close()
    return recipes

def get_recipe_by_id(recipe_id):
    """
    取得單筆食譜詳細資訊，包含材料與步驟。
    """
    conn = get_db_connection()
    recipe = conn.execute('SELECT * FROM recipes WHERE id = ?', (recipe_id,)).fetchone()
    if recipe:
        recipe = dict(recipe)
        recipe['ingredients'] = conn.execute(
            'SELECT * FROM ingredients WHERE recipe_id = ?', (recipe_id,)
        ).fetchall()
        recipe['steps'] = conn.execute(
            'SELECT * FROM steps WHERE recipe_id = ? ORDER BY step_number ASC', (recipe_id,)
        ).fetchall()
    conn.close()
    return recipe

def create_recipe(data):
    """
    新增一筆食譜記錄。
    data 應包含: title, description, image_url, category_id, ingredients, steps
    """
    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO recipes (title, description, image_url, category_id) VALUES (?, ?, ?, ?)',
            (data['title'], data.get('description'), data.get('image_url'), data.get('category_id'))
        )
        recipe_id = cur.lastrowid
        
        # 插入材料
        for ing in data.get('ingredients', []):
            cur.execute(
                'INSERT INTO ingredients (recipe_id, name, amount) VALUES (?, ?, ?)',
                (recipe_id, ing['name'], ing['amount'])
            )
            
        # 插入步驟
        for i, step in enumerate(data.get('steps', []), 1):
            cur.execute(
                'INSERT INTO steps (recipe_id, step_number, instruction) VALUES (?, ?, ?)',
                (recipe_id, i, step['instruction'])
            )
            
        conn.commit()
        return recipe_id
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def update_recipe(recipe_id, data):
    """
    更新食譜。
    """
    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            'UPDATE recipes SET title = ?, description = ?, image_url = ?, category_id = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
            (data['title'], data.get('description'), data.get('image_url'), data.get('category_id'), recipe_id)
        )
        
        # 更新材料 (先刪除後新增)
        cur.execute('DELETE FROM ingredients WHERE recipe_id = ?', (recipe_id,))
        for ing in data.get('ingredients', []):
            cur.execute(
                'INSERT INTO ingredients (recipe_id, name, amount) VALUES (?, ?, ?)',
                (recipe_id, ing['name'], ing['amount'])
            )
            
        # 更新步驟 (先刪除後新增)
        cur.execute('DELETE FROM steps WHERE recipe_id = ?', (recipe_id,))
        for i, step in enumerate(data.get('steps', []), 1):
            cur.execute(
                'INSERT INTO steps (recipe_id, step_number, instruction) VALUES (?, ?, ?)',
                (recipe_id, i, step['instruction'])
            )
            
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def delete_recipe(recipe_id):
    """
    刪除食譜。
    """
    conn = get_db_connection()
    conn.execute('DELETE FROM recipes WHERE id = ?', (recipe_id,))
    conn.commit()
    conn.close()

def toggle_favorite(recipe_id):
    """
    切換收藏狀態。
    """
    conn = get_db_connection()
    recipe = conn.execute('SELECT is_favorite FROM recipes WHERE id = ?', (recipe_id,)).fetchone()
    if recipe:
        new_status = 1 if not recipe['is_favorite'] else 0
        conn.execute('UPDATE recipes SET is_favorite = ? WHERE id = ?', (new_status, recipe_id))
        conn.commit()
    conn.close()
