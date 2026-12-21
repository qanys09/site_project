# 1. Импортируем нужные инструменты из библиотеки Flask
from flask import Flask, render_template, request
import time

# 2. Создаем приложение-сервер
app = Flask(__name__)

# 3. Маршрут: что делать, когда открывают главную страницу "/"
@app.route("/")
def index():
    # Flask сам найдет файл templates/index.html и отправит его в браузер
    return render_template("index.html")




def log_speed(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        ms = round({time.time() - start} *1000, 2)
        print (f"[LOG] {func.__name} выполнен за {ms} мс")


        return result
    wrapper.__name__=func.__name__
    return wrapper 



class Movie:
    def __init__(self, title ,genre, year, rating, review):
        self.title = title
        self.genre = genre
        self.year = year
        self.rating = rating
        self.review = review

    def get_badge(self):
        if self.rating >=9:
            return "Шедевр"
        elif self.rating >= 7:
            return "Годный"
        else:
            return "На раз"

def bubble_sort_movies(items):
    movies = list(items)
    n = len(movies)
    for i in range(n):
        swapped = False
        for j in range (0, n-i-1):
            if movies[j].rating < movies[j+1].rating:
                movies[j], movies[j+1] = movies[j+1], movies[j]
                swapped = True

            if not swapped:
                break
        return movies 


class MovieCatalog:
    def __init__(self):
        self.movies = []

    def add_movie(self, title ,genre, year, rating, review):
        movie = Movie(title ,genre, year, rating, review)
        self.movies.append(movie)
        return movie

    def get_top_movies(self):
        return bubble_sort_movies(self.movies)


    def get_stats(self):
        total = len(self.movies)
        if total == 0:
            return{"total":0, "avg_rating": 0, "best": "Пока"}
        score_sum = 0
        for m in self.movies:
            score_sum += m.rating
        avg = round(score_sum / total, 1)

        top_list = self.get_top_movies()
        return {
            "total": total,
            "avg_rating": avg,
            "best": top_list[0].title
        }
    

catalog = MovieCatalog()
catalog.add_movie("Интерстеллар", "Фантастика", 2014, 10 , "Top")
catalog.add_movie("Начало", "Триллер", 2010, 9 , "Хорош филь")
catalog.add_movie("Шрек", "Комедия", 2001, 8 , "Классика")



@app.route("/", methods =["GET"])
@log_speed
def index():
    selection_genre = request.args.get("genre", "Все")
    all_movies = catalog.get_top_movies()

    if selection_genre != "Все":
        filtered= []
        for m in all_movies:
            if m.genre == selection_genre:
                filtered.append(m)
    else:
        filtered = all_movies

    stats = catalog.get_stats()


    return render_template(
        "index.html" ,
        movies = filtered,
        stats = stats,
        selection_genre = selection_genre,
        message = None,
        error = None,
    )


@app_route("/add", methods = ["POST"])
@log_speed
def add ():
    title = request.form.get("title", "").strip
    genre = request.form.get("genre", "Фантастика").strip
    year_text = request.form.get("year", "2024").strip
    rating_text = request.form.get("rating", "9").strip
    review = request.form.get("review", "").strip

    message = None
    error = None

    if title == "":
        error = "Введите назывние фильма"

    elif not rating_text.isdigit():
        error = "Оценка должно быть целым числом от 1 до 10"

    else:
        rating = int(rating_text)
        if rating <1 or rating >10:
            error = "Оценка должно быть в диапазоне от 1 до 10"
        else:
            if year_text.isdigit()
                year = int(year_text)
            else:
                year = 2024

            if review == "":
                review = "Без комментариев"

            catalog.add_movie(title, genre, year, rating, review)
            message = f"Фильм ({title}) добавлен!"

            return render_template(
                "index.html",
                movies = catalog.get_top_movies(),
                stats = catalog.get_stats(),
                selected_genre = "Все",
                message = message,
                error = error,
            )
    return render_template("index.html")







# 4. Запуск локального сервера
if __name__ == "__main__":
    app.run(debug=True)