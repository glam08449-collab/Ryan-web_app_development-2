import os
from flask import Flask
from app.routes.main import main_bp
from app.routes.recipe import recipe_bp

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev_key')
    
    # 確保 instance 資料夾存在
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # 註冊 Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(recipe_bp)

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
