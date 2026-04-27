import pickle
import streamlit as st
import pandas as pd
import os

# Load the CSV file using relative path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
music_data = pd.read_csv(os.path.join(BASE_DIR, 'spotify_millsongdata.csv'))

# Function to get lyrics (limited to 3 lines)
def get_song_lyrics(song_name):
    song_entry = music_data[music_data['song'] == song_name]
    if not song_entry.empty:
        lyrics = song_entry['text'].values[0]
        return "\n".join(lyrics.splitlines()[:3])
    else:
        return "Lyrics not found."

# Function to get recommendations
def recommend(song):
    index = music[music['song'] == song].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_music_names = []
    recommended_music_artists = []
    for i in distances[1:6]:
        recommended_music_names.append(music.iloc[i[0]].song)
        recommended_music_artists.append(music.iloc[i[0]].artist)
    return recommended_music_names, recommended_music_artists

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

/* Background - light warm beige */
.stApp {
    background: linear-gradient(160deg, #f5e6c8, #e8d0a0, #f0ddb0);
    min-height: 100vh;
}

/* Header */
.main-header {
    text-align: center;
    padding: 2rem 0 1rem 0;
}
.main-header h1 {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(90deg, #7a4f1e, #b07828, #7a4f1e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.2rem;
}
.main-header p {
    color: #9a7040;
    font-size: 1rem;
    font-weight: 300;
}

/* Selectbox label */
label {
    color: #5a3a10 !important;
    font-size: 0.95rem !important;
}

/* Button */
.stButton > button {
    background: linear-gradient(90deg, #c8964a, #deb887);
    color: #3a2008;
    font-family: 'Poppins', sans-serif;
    font-weight: 700;
    font-size: 1rem;
    border: none;
    border-radius: 50px;
    padding: 0.6rem 2.5rem;
    width: 100%;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(180, 130, 60, 0.3);
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(180, 130, 60, 0.5);
}
.stButton > button:active, .stButton > button:focus {
    background: linear-gradient(90deg, #c8964a, #deb887) !important;
    color: #3a2008 !important;
    border: none !important;
}

/* Song cards */
.song-card {
    background: rgba(255, 248, 235, 0.75);
    border: 1px solid rgba(200, 150, 74, 0.35);
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 1rem;
    backdrop-filter: blur(8px);
    transition: all 0.3s ease;
    animation: fadeInUp 0.5s ease forwards;
    box-shadow: 0 2px 12px rgba(180, 130, 60, 0.1);
}
.song-card:hover {
    background: rgba(255, 248, 235, 0.95);
    border-color: rgba(200, 150, 74, 0.6);
    transform: translateX(6px);
    box-shadow: 0 4px 20px rgba(180, 130, 60, 0.2);
}
.song-number {
    font-size: 0.72rem;
    color: #c8964a;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 0.3rem;
}
.song-title {
    font-size: 1.2rem;
    font-weight: 700;
    color: #3a2008;
    margin-bottom: 0.1rem;
}
.song-artist {
    font-size: 0.9rem;
    color: #8a5a20;
    font-weight: 500;
    margin-bottom: 0.6rem;
}
.song-lyrics {
    font-size: 0.82rem;
    color: #9a7a50;
    font-style: italic;
    line-height: 1.6;
    border-left: 3px solid #deb887;
    padding-left: 0.8rem;
}

/* Fade in animation */
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* Results header */
.results-header {
    color: #9a7040;
    font-size: 0.85rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin: 1.5rem 0 1rem 0;
    font-weight: 500;
}
</style>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>🎵 Music Recommender</h1>
    <p>Discover songs that match your vibe</p>
</div>
""", unsafe_allow_html=True)

# ── Load model ───────────────────────────────────────────────────────────────
music = pickle.load(open(os.path.join(BASE_DIR, 'df.pkl'), 'rb'))
similarity = pickle.load(open(os.path.join(BASE_DIR, 'similarity.pkl'), 'rb'))

# ── Input ────────────────────────────────────────────────────────────────────
music_list = music['song'].values
selected_song = st.selectbox("🎧 Choose a song you like", music_list)

st.write("")
clicked = st.button("Show Recommendations")

# ── Results ──────────────────────────────────────────────────────────────────
if clicked:
    recommended_music_names, recommended_music_artists = recommend(selected_song)
    st.markdown('<p class="results-header">✦ Recommended for you</p>', unsafe_allow_html=True)
    for i in range(5):
        lyrics = get_song_lyrics(recommended_music_names[i])
        lyrics_html = lyrics.replace('\n', '<br>')
        st.markdown(f"""
        <div class="song-card">
            <div class="song-number">#{i+1} PICK</div>
            <div class="song-title">{recommended_music_names[i]}</div>
            <div class="song-artist">🎤 {recommended_music_artists[i]}</div>
            <div class="song-lyrics">{lyrics_html}</div>
        </div>
        """, unsafe_allow_html=True)