# 1. Импортируем нужные инструменты из библиотеки Flask
from flask import Flask, render_template

# 2. Создаем приложение-сервер
app = Flask(__name__)

# 3. Маршрут: что делать, когда открывают главную страницу "/"
@app.route("/")
def index():
    # Flask сам найдет файл templates/index.html и отправит его в браузер
    return render_template("index.html")

# 4. Запуск локального сервера
if __name__ == "__main__":
    app.run(debug=True)