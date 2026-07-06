import pandas as pd
import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

#LOAD DATASET
movies=pd.read_csv("C:\\Users\\admin\\Downloads\\ml-latest-small\\ml-latest-small\\movies.csv")

#TF-IDF
tfidf=TfidfVectorizer(stop_words='english')

movies['genres']=movies['genres'].fillna('')

tfidf_matrix=tfidf.fit_transform(movies['genres'])

#COSINE SIMILARITY
cosine_sim=cosine_similarity(tfidf_matrix,tfidf_matrix)

#MOVIE TITLE -> INDEX MAPPING
indices=pd.Series(movies.index,index=movies['title']).drop_duplicates()

def get_index(movie_name):
    movie_name=movie_name.lower().strip()

#EXACT MATCH FIRST
    for key in indices.index:
        if key.lower()==movie_name:
            return indices[key]

#PARTIAL MATCH  ONLY IF EXACT MATCH NOT FOUND
    for key in indices.keys():
        if movie_name in key.lower():
            return indices[key]
    return None


def recommend(movie_name):
  idx= get_index(movie_name)

  if idx is None:
     return []

#DEBUG START
  print('User searched:',movie_name)
  print('Index used:',idx)
  print('Movie selected:',movies.iloc[idx]['title'])
  #DEBUG END

  sim_scores=list(enumerate(cosine_sim[idx]))

  sim_scores=sorted(sim_scores,key=lambda x:x[1],reverse=True)

  sim_scores=sim_scores[1:6]

  movie_indices=[i[0] for i in sim_scores]

  recommendations=[]

  for i in movie_indices:
      movie_title=movies.iloc[i]['title']
      movie_genres=movies.iloc[i]['genres'].split('|')
      movie_info=fetch_poster(movie_title)

      recommendations.append({
          'title':movie_title,
          'poster':movie_info["poster"],
          'rating':movie_info['rating'],
          'year':movie_info['year'],
          'genres':movie_genres
      })
  print("Total recommendations:",len(recommendations))
  recommendations.sort(key=lambda movie:float(movie["rating"])
                       if movie["rating"]!="N/A" else 0, reverse=True)
  return recommendations

def recommend_by_genre(genre):
    filtered_movies = movies[movies['genres'].str.contains(genre, case=False, na=False)]

    recommendations = []

    for _, movie in filtered_movies.head(20).iterrows():
        movie_title = movie['title']
        movie_genres = movie['genres'].split('|')
        poster = fetch_poster(movie_title)

        recommendations.append({
            'title': movie_title,
            'poster': poster,
            'genres': movie_genres
        })
    recommendations.sort(
        key=lambda movie:float(movie["rating"]) if
        movie["rating"] !="N/A" else 0, reverse=True
    )

    return recommendations

#API KEY
API_KEY="971f0c88"
poster_cache = {}

#ADD fetch_poster() FUNCTION
def fetch_poster(movie_title):
    global poster_cache

    if movie_title in poster_cache:
        print("Loaded from cache:",movie_title)
        return poster_cache[movie_title]
    clean_title = movie_title.split("(")[0].strip()

    url = f"https://www.omdbapi.com/?apikey={API_KEY}&t={clean_title}"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        poster = data.get("Poster", "https://via.placeholder.com/300x450?text=No+Poster")

        if poster == "N/A":
            poster = "https://via.placeholder.com/300x450?text=No+Poster"

        rating = data.get("imdbRating", "N/A")
        year = data.get("Year", "N/A")

        movie_data={
            "poster": poster,
            "rating": rating,
            "year": year
        }
        poster_cache[movie_title] = movie_data
        return movie_data

    except Exception as e:
        print("Poster Error:", e)

        return {
            "poster": "https://via.placeholder.com/300x450?text=No+Poster",
            "rating": "N/A",
            "year": "N/A"
        }