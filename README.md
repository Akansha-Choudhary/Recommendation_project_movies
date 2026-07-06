# 🎬 Movie Recommendation System

A Content-Based Movie Recommendation System built using **Python, Flask, TF-IDF Vectorization, and Cosine Similarity**. The application recommends similar movies based on genre similarity and displays movie posters, IMDb ratings, release year, and genre information using the **OMDb API**.

---

## 🚀 Features

✅ Content-Based Movie Recommendation

✅ Genre-Based Recommendation

✅ TF-IDF Vectorization

✅ Cosine Similarity Matching

✅ Smart Movie Search

✅ Autocomplete Suggestions

✅ Movie Posters using OMDb API

✅ IMDb Rating Display

✅ Release Year Display

✅ Genre Badges

✅ Total Recommended Movies Count

✅ Genre Count Summary

✅ Poster Caching for Better Performance

✅ Error Handling for Missing Movies

✅ Responsive User Interface

---

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- Scikit-Learn
- Requests
- TF-IDF Vectorizer
- Cosine Similarity
- OMDb API
- HTML
- CSS
- Jinja2

---

## 📌 Project Overview

This project is a **Content-Based Movie Recommendation System** that recommends movies based on genre similarity. It uses **TF-IDF Vectorization** to convert movie genres into numerical vectors and **Cosine Similarity** to measure similarity between movies. The application also fetches movie posters, IMDb ratings, and release years using the OMDb API to provide a better user experience.

---

## ⚙️ How It Works

### Step 1: Dataset Loading

The MovieLens dataset is loaded using Pandas.

### Step 2: Data Preprocessing

Missing values in the genres column are handled before feature extraction.

### Step 3: Feature Extraction

Movie genres are converted into numerical vectors using TF-IDF Vectorization.

### Step 4: Similarity Calculation

Cosine Similarity is calculated between all movie vectors.

### Step 5: Movie Search

Users can search for a movie using the search bar with autocomplete suggestions.

### Step 6: Movie Recommendation

The system finds the most similar movies based on cosine similarity scores.

### Step 7: Genre-Based Recommendation

Users can click a genre button to explore movies belonging to that specific genre.

### Step 8: Movie Details

Movie posters, IMDb ratings, and release year are fetched dynamically using the OMDb API.

### Step 9: Performance Optimization

Frequently accessed movie details are cached to reduce repeated API calls and improve response time.

---

## 🧠 Machine Learning Concepts Used

### TF-IDF (Term Frequency-Inverse Document Frequency)

Converts movie genres into numerical vectors by assigning importance to each genre.

### Cosine Similarity

Measures similarity between movie vectors and recommends the most similar movies.

### Content-Based Filtering

Recommends movies based on their content (genres) instead of user ratings or preferences.

---

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── recommendation.py
├── README.md
├── movies.csv
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
└── requirements.txt
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/movie-recommendation-system.git
```

### Navigate to Project Folder

```bash
cd movie-recommendation-system
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000/
```

---

## 🎯 Sample Workflow

1. Enter a movie name.
2. Select a movie from autocomplete suggestions.
3. Click **Recommend**.
4. View similar movie recommendations.
5. Check IMDb ratings, release year, and genres.
6. Click any genre button to explore more movies from that genre.

---

## 📸 Screenshots

### 🏠 Home Page

(Add Screenshot Here)

### 🎥 Recommendation Result

(Add Screenshot Here)

### 🎭 Genre Recommendation

(Add Screenshot Here)

### ⭐ Movie Details (Poster, Rating & Year)

(Add Screenshot Here)

---

## 🔮 Future Improvements

- TMDb API Integration
- User Authentication
- Favorite Movies
- Movie Trailer Integration
- Collaborative Filtering
- Database Integration
- Responsive Mobile Design

---

## 👩‍💻 Author

**Akansha Choudhary**



GitHub: https://github.com/yourusername

---

## 📄 License

This project is developed for educational and learning purposes.

---

## ⭐ If You Like This Project

If you found this project helpful, consider giving it a ⭐ on GitHub.

---

## 🙏 Acknowledgements

- MovieLens Dataset
- OMDb API
- Scikit-learn Documentation
- Flask Documentation