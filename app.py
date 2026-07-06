from flask import Flask, render_template, request
from recommendation import recommend,recommend_by_genre,movies
from collections import Counter

print("Flask app started")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    recommendations = []
    count = 0
    genre_count ={}

    if request.method == "POST":

        movie_name = request.form["movie"]
        selected_genre = request.form.get("genre","All")
        print("Movie:", movie_name)
        print("Selected genre:", selected_genre)

        try:
            if selected_genre == "All":
                recommendations =recommend(movie_name)
            else:
                recommendations=recommend_by_genre(selected_genre)
            count =len(recommendations)

            all_genres= []
            for movie in recommendations:
                all_genres.extend(movie['genres'])
            genre_count = dict(Counter(all_genres))

            if selected_genre !="All":
                recommendations = [
                    movie for movie in recommendations
                    if selected_genre in movie['genres']
                ]
                count = len(recommendations)


        except Exception as e:
            count=0
            print("Error:", e)
            recommendations = ["Movie not found,please try another"]

    movie_titles=movies['title'].tolist()
    return render_template(
        "index.html",
        recommendations=recommendations,
        movie_titles=movies['title'].tolist(),
        count=count,
        genre_count=genre_count
    )


print("before app.run")

if __name__ == "__main__":
    print("inside main")
    app.run(debug=True)
