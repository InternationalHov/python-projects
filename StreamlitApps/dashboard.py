import streamlit as st
import requests
import random
import json
st.set_page_config(
    page_title="Craig's Dashboard",
    page_icon="🏠"
    )
def get_weather(latitude, longitude):
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&current=temperature_2m"
    )
    response = requests.get(url)
    data = response.json()
    return data["current"]["temperature_2m"]
def load_movies():
    try:
        with open("movies.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
            return [
            {
                "name": "Interstellar", 
                "rating": 8.7
            },
            {
                "name": "The Matrix", 
                "rating": 8.7
            },
            {
                "name": "Inception", 
                "rating": 8.8
            },
            {
                "name": "The Dark Knight", 
                "rating": 9.0
            },
            {
                "name": "Alien", 
                "rating": 8.4
            }
            ]
def save_movies():
    with open("movies.json", "w") as file:
        json.dump(movies, file, indent=4)
movies = load_movies()
api_key = "b542e990"
def load_games():
    try:
        with open("games.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
            return [
            {
                "name": "Factorio",
                "hours": 800
            },
            {
                "name": "Satisfactory",
                "hours": 250
            }
        ]
def save_games():
    with open("games.json", "w") as file:
        json.dump(games, file, indent=4)
games = load_games()
def get_movie_data(movie):
    url = (
        f"https://www.omdbapi.com/"
        f"?apikey={api_key}"
        f"&t={movie}"
    )
    response = requests.get(url)
    return response.json()
def display_movie(data):
    st.subheader(data["Title"])
    col1, col2 = st.columns(2)
    with col1:
        if data["Poster"] != "N/A":
            st.image(data["Poster"])
    with col2:
        st.write(f"**Year:** {data['Year']}")
        st.write(f"**Genre:** {data['Genre']}")
        st.write(f"**Director:** {data['Director']}")
        st.write(f"**IMDB Rating:** {data['imdbRating']}")
    st.write("### Plot")
    st.write(data["Plot"])
def display_home():
    st.header("🏠 Home")
    st.write(
        "Welcome to your personal dashboard."
        )
    total_hours = sum(
        game["hours"] for game in games
        )
    col1,col2,col3, col4 = st.columns(4)
    with col1:
        st.metric(
        "Movies Saved",
        len(movies)
        )
    with col2:
            st.metric(
            "Games Saved",
            len(games)
        )
    with col3:
            st.metric(
                "Highest Rated Movie",
                highest_rated["rating"]
            )
            st.caption(highest_rated["name"])
    with col4:
            st.metric(
            "Total Gaming Hours",
            total_hours
        )
    latitude, longitude = cities["Sheffield"]
    temp = get_weather(
         latitude,
         longitude
    )
    st.metric(
        "Sheffield Temperature",
        f"{temp}°C"
    )
    response = requests.get(
        "https://api.adviceslip.com/advice"
    )
    data = response.json()
    st.subheader("💡 Advice of the Day")
    st.info(data["slip"]["advice"])
def display_movies():
    st.header ("🎬 Movie Database")
    movie = st.text_input("Search for a movie")
    if st.button("🔍 Search Movie"):
        data = get_movie_data(movie)
        if data["Response"] == "True":
            display_movie(data)
        else:
            st.error("Movie not found.")
    if st.button ("🎲 Random Movie"):
        movie = random.choice(movies)
        data = get_movie_data(movie["name"])
        display_movie(data)
    with st.expander("➕ Add Movie"):
        movie_to_add = st.text_input("Movie Name",
        key="add_movie"
        )
    if st.button("Add Movie"):
        data = get_movie_data(movie_to_add)
        if data["Response"] == "True":
             exists = False
        for movie in movies:
            if movie["name"].strip().lower() == data["Title"].strip().lower():
                exists = True
                break
            if exists:
                st.warning("Movie already exists.")
            else:
                movies.append(
                    {
                        "name": data["Title"],
                        "rating": float(data["imdbRating"])
                    }
                )
            save_movies()
            st.success(f"{data['Title']} added!"
            )
        else:
            st.error("Movie not found.")
    with st.expander("🗑 Delete Movie"):
            movie_to_delete = st.selectbox(
            "Choose a Movie",
            [movie["name"] for movie in movies],
            key="delete_movie"
            )
    if st.button("Delete Movie"):
        for movie in movies:
            if movie["name"] == movie_to_delete:
                movies.remove(movie)
                save_movies()
                st.success(
                f"{movie_to_delete} removed."
                )
                break
    st.write("---")
    st.subheader("⭐ Saved Movies")
    sorted_movies = sorted(
        movies,
        key=lambda movie: movie.get("rating", 0),
        reverse=True
        )
    for index, movie in enumerate(sorted_movies):
        if st.button(
            f"{movie['name']} ⭐ {movie['rating']}",
            key=f"movie_{index}"
        ):
            data = get_movie_data(movie["name"])
            display_movie(data)
        movie_chart_data = {
            movie["name"]: movie["rating"]
            for movie in movies
        }
    st.subheader("📊 Movie Ratings")
    st.bar_chart(movie_chart_data)
def display_games():
    st.header("🎮 Game Library")
    st.write("---")
    most_played = games[0]
    for game in games:
        if game["hours"] > most_played["hours"]:
            most_played = game
            total_hours = sum(
            game["hours"] for game in games
        )
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric(
                "Total Hours",
                total_hours
            )
            with col2:
                st.metric(
                "Most Played",
                most_played["name"]
            )
            with col3:
                st.metric(
                "Games Saved",
                len(games)
            )
    st.subheader("🎮 Games")
    st.table(games)
    chart_data = {
            game["name"]: game["hours"]
            for game in games
        }
    st.subheader("📊 Hours Played")
    st.bar_chart(chart_data)
    search_game = st.text_input(
            "Search Games"
        )
    if search_game:
        for game in games:
            if search_game.lower() in game["name"].lower():
                st.write(
                f"{game['name']} "
                f"({game['hours']} hours)"
                    )
    with st.expander("➕ Add Game"):
            new_game = st.text_input("Game Name")
            hours = st.number_input(
                "Hours Played",
                min_value=0
            )
            if st.button("Add Game"):
                games.append(
                    {
                        "name": new_game,
                        "hours": hours
                    }
                )
                save_games()
                st.success(f"{new_game} added!")
    with st.expander("🗑 Delete Game"):
            game_to_delete = st.selectbox(
                "Choose a game",
                [game["name"] for game in games],
                key="delete_game"
            )
            if st.button("Delete Game"):
                for game in games:
                    if game["name"] == game_to_delete:
                        games.remove(game)
                        save_games()
                        st.success(
                            f"{game_to_delete} removed."
                        )
                        break
    with st.expander("✏️ Edit Hours"):
            game_to_edit = st.selectbox(
                "Choose a game",
                [game["name"] for game in games],
                key="edit_game"
            )
            new_hours = st.number_input(
                "Enter new hours played",
                min_value=0
            )
            if st.button("Edit Hours"):
                for game in games:
                    if game["name"] == game_to_edit:
                        game["hours"] = new_hours
                        save_games()
                        st.success(
                            f"{game_to_edit} updated to "
                            f"{new_hours} hours."
                        )
                        break
def display_weather():
    st.header ("🌦 Weather")
    city = st.selectbox(
        "Choose a city",
        list(cities.keys())
        )
    latitude, longitude = cities[city]
    temp = get_weather(
        latitude,
        longitude
        )
    st.metric(
        label=f"{city} Temperature",
        value=f"{temp}°C"
        )
    if temp < 10:
        st.info("🥶 Cold today.")
    elif temp < 20:
        st.info("🧥 Bit chilly today.")
    else:
        st.success("😎 Nice and warm today.")
def display_advice():
    st.header ("💡 Advice")
    if st.button("Get Advice"):
        response = requests.get(
            "https://api.adviceslip.com/advice"
            )
        data = response.json()
        st.success(data["slip"]["advice"])
cities = {
    "Sheffield": (53.38, -1.47),
    "London": (51.5074, -0.1278),
    "Manchester": (53.4808, -2.2451),
    "Edinburgh": (55.9533, -3.1883)
        }
highest_rated = max(
    movies,
    key=lambda movie: movie.get("rating", 0)
)
page = st.sidebar.selectbox(
    "Choose a section",
    [
    "🏠 Home",
    "🎬 Movie Database",
    "🎮 Game Library",
    "🌦 Weather",
    "💡 Advice"
    ]
        )
if page == "🏠 Home":
    display_home()
elif page == "🎬 Movie Database":
    display_movies()
elif page == "🎮 Game Library":
    display_games()
elif page == "🌦 Weather":
    display_weather()
elif page == "💡 Advice":
    display_advice()