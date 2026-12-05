import streamlit as st
import pickle

# Load pickled files
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Functions
def get_movie_index(name):
    for i in movies.index:
        if movies.loc[i, "title"].lower() == name.lower():
            return i
    return -1

def get_movie_name(index):
    return movies.loc[index, "title"]

def get_recommendation(name):
    mindex = get_movie_index(name)
    if mindex == -1:
        return []
    
    similarity_scores = list(enumerate(similarity[mindex]))
    sorted_movies = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
    recommended = [get_movie_name(i[0]) for i in sorted_movies[1:6]]
    
    return recommended

# Streamlit UI Setup
st.set_page_config(page_title="🎬 Movie Recommender", layout="centered")
st.markdown("<h1 style='text-align: center;'>🎥 Movie Recommendation System</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: grey;'>Get smart movie suggestions based on your favorites 🍿</h4>", unsafe_allow_html=True)
st.markdown("---")

# Dropdown input
movie_list = movies['title'].values
selected_movie = st.selectbox("🎬 Select a movie you like:", movie_list)

# Input Section
# movie_input = st.text_input("🔍 Enter a movie name to get recommendations:")

if st.button("🎯 Recommend"):
    if selected_movie.strip() == "":
        st.warning("⚠️ Please enter a movie name.")
    else:
        recommendations = get_recommendation(selected_movie)
        if recommendations:
            st.success("🎉 Top 5 Recommended Movies for You:")
#             st.markdown(
#     """
#     <div style="
#         background-color: #fff3cd;
#         color: #856404;
#         padding: 15px;
#         border-radius: 10px;
#         border: 1px solid #ffeeba;
#         font-weight: bold;
#         font-size: 16px;
#         ">
#         🎉 Top 5 Recommended Movies for You:
#     </div>
#     """, unsafe_allow_html=True
# )


            for i, movie in enumerate(recommendations, 1):
                st.markdown(f"**{i}. {movie}**")
            # st.success("🎉 Recommendations ready! Enjoy your movies!")
            st.balloons()   
            # st.snow()  # Or replace with st_lottie(confetti) if installed

        else:
            st.error("🚫 Movie not found! Please check the name and try again.")

# Optional Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: grey;'>Made with ❤️ using Streamlit</p>", unsafe_allow_html=True)
