from app import create_app
from app.models.migrations import init_db
from flask import send_from_directory
import os
app = create_app()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
VUE_DIST_DIR = os.path.join(BASE_DIR, "vue_app", "dist")

# 所有非API路由都返回Vue的index.html，由Vue路由接管
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    # 如果请求的是静态文件，直接返回
    if path and os.path.exists(os.path.join(VUE_DIST_DIR, path)):
        return send_from_directory(VUE_DIST_DIR, path)
    # 否则返回index.html
    return send_from_directory(VUE_DIST_DIR, "index.html")






# 初始化数据库
with app.app_context():
    init_db(app)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)