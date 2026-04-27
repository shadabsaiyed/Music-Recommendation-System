# 🎵 Music Recommender System

A content-based music recommendation web app built with **Python**, **Streamlit**, and the **Spotify API**. Select any song from the dropdown and instantly get 5 similar song recommendations with album covers and a lyrics preview.

---

## 📸 Features

- Recommends 5 similar songs based on lyrics similarity
- Fetches real album cover images via the Spotify API
- Displays a 3-line lyrics preview for each recommended song
- Clean and interactive web UI powered by Streamlit

---

## 🧠 How It Works

1. Song lyrics from the dataset are vectorized using **TF-IDF**
2. **Cosine Similarity** is computed between all songs
3. When you pick a song, the app finds the 5 most similar songs based on their lyrics
4. Album covers are fetched in real-time from the **Spotify API**

---

## 🛠️ Technologies Used

- Python
- Streamlit (Web UI)
- Scikit-learn (TF-IDF + Cosine Similarity)
- Spotipy (Spotify API)
- Pandas, NumPy
- Pickle (model serialization)

---

## 📁 Project Structure

```
Music-recommendation-system/
├── app.py                        # Main Streamlit web app
├── Model Training.ipynb          # Jupyter notebook to train and generate model files
├── spotify_millsongdata.csv      # Dataset with song lyrics
├── df.pkl                        # Pre-trained song dataframe (generated)
├── similarity.pkl                # Pre-trained similarity matrix (generated)
├── requirements.txt              # Python dependencies
├── .gitignore
└── README.md
```

---

## ▶️ How to Run

### Prerequisites
- Python 3.8 or above

### Steps

**1. Clone the repository**
```bash
git clone https://github.com/your-username/Music-recommendation-system.git
cd Music-recommendation-system
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the app**
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📌 Notes

- The dataset contains ~57,000 songs with lyrics
- Recommendations are based on **lyrical similarity**, not genre or audio features
- Model files (df.pkl, similarity.pkl) are pre-generated and included in the repo

---

## 👨‍💻 Author

Your Name — [GitHub Profile](https://github.com/your-username)
