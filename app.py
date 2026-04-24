# Импортируем Flask - это основной класс для создания веб-приложения
from flask import Flask, render_template

# Создаем экземпляр приложения Flask
# __name__ помогает Flask понять где искать файлы (templates, static)
app = Flask(__name__)

# Декоратор @app.route определяет URL адрес
# '/' означает главную страницу (например, http://localhost:5000/)
@app.route('/')
def home():
    # Эта функция вызывается когда пользователь заходит на главную страницу
    # render_template ищет файл index.html в папке templates
    return render_template('index.html')

# Это запускает веб-сервер только если файл запущен напрямую
# debug=True означает что сервер будет перезагружаться при изменении кода
if __name__ == '__main__':
    app.run(debug=True)
else:
    # Для production (Render, Heroku и т.д.)
    app.run(host='0.0.0.0', port=5000)
