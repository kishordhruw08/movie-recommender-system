import streamlit as st
import pickle
import pandas as pd
import requests
import os

LOCAL_FALLBACK = "assets/no_poster.png"


# -------------------- CONFIG --------------------

requests.packages.urllib3.util.connection.HAS_IPV6 = False

API_KEY = "5bcd18a8b4e257a5fd39960a0acc6f66"

# -------------------- POSTER FETCH --------------------

@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    params = {
        "api_key": "5bcd18a8b4e257a5fd39960a0acc6f66",
        "language": "en-US"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500/{poster_path}"
        else:
            return LOCAL_FALLBACK

    except requests.exceptions.RequestException:
        return LOCAL_FALLBACK

# -------------------- RECOMMENDATION LOGIC --------------------

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters

# -------------------- LOAD DATA --------------------

movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

# -------------------- STREAMLIT UI --------------------

st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a movie",
    movies['title'].values
)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.markdown(
                f"""
                <p style="
                    text-align:center;
                    font-weight:600;
                    height:60px;
                ">
                {names[i]}
                </p>
                """,
                unsafe_allow_html=True
            )

            st.image(
                posters[i],
                width=150
            )
