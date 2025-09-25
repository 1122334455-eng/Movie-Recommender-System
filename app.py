import streamlit as st
import pickle
import pandas as pd
import requests

# ✅ Fetch movie details (poster, rating, overview)
def fetch_details(movie_id):
    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    )
    data = response.json()
    poster = "https://image.tmdb.org/t/p/w500/" + data["poster_path"]
    rating = data.get("vote_average", "N/A")
    overview = data.get("overview", "No overview available.")
    return poster, rating, overview


# ✅ Recommend movies
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    recommended_ratings = []
    recommended_overviews = []

    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        poster, rating, overview = fetch_details(movie_id)
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(poster)
        recommended_ratings.append(rating)
        recommended_overviews.append(overview[:100] + "...")  # short preview
    return recommended_movies, recommended_movies_posters, recommended_ratings, recommended_overviews


# ✅ Load data
movies_dict = pickle.load(open(r"C:\\Users\\Sharif Khan\\PycharmProjects\\MoviesRecommenderSystem\\movie_dict.pkl", "rb"))
similarity = pickle.load(open(r"C:\\Users\\Sharif Khan\\PycharmProjects\\MoviesRecommenderSystem\\similarity.pkl", "rb"))
movies = pd.DataFrame(movies_dict)

# ✅ Custom CSS Styling
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #1f1f1f, #3e3e3e);
        color: white;
    }
    .stSelectbox label {
        font-size: 18px;
        font-weight: bold;
        color: #FFD700;
    }
    .recommend-card {
        background: #222;
        padding: 15px;
        border-radius: 12px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.4);
        text-align: center;
    }
    .recommend-title {
        font-size: 16px;
        font-weight: bold;
        margin: 10px 0;
        color: #00CED1;
    }
    .recommend-rating {
        font-size: 14px;
        color: #FFD700;
        margin-bottom: 8px;
    }
    .recommend-overview {
        font-size: 12px;
        color: #ccc;
    }
    </style>
""", unsafe_allow_html=True)

# ✅ Streamlit UI
st.title(" Movie Recommender System")

selected_movie_name = st.selectbox(
    "🎥 Choose a movie you like:",
    movies["title"].values
)

if st.button("✨ Recommend"):
    names, posters, ratings, overviews = recommend(selected_movie_name)

    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            st.markdown(f"""
                <div class="recommend-card">
                    <img src="{posters[idx]}" width="100%">
                    <div class="recommend-title">{names[idx]}</div>
                    <div class="recommend-rating">⭐ {ratings[idx]}</div>
                    <div class="recommend-overview">{overviews[idx]}</div>
                </div>
            """, unsafe_allow_html=True)
