import sqlite3
import os

def init_db():
    if not os.path.exists('instance'):
        os.makedirs('instance')
    
    conn = sqlite3.connect(os.path.join('instance', 'database.db'))
    with open('database/schema.sql', 'r') as f:
        conn.executescript(f.read())
    
    # 預設一些分類
    categories = ['中式', '西式', '日式', '甜點', '飲品']
    for cat in categories:
        try:
            conn.execute('INSERT INTO categories (name) VALUES (?)', (cat,))
        except sqlite3.IntegrityError:
            pass
            
    conn.commit()
    conn.close()
    print("資料庫初始化完成！")

if __name__ == '__main__':
    init_db()
