# Movie Recommendation System

A Machine Learning project that recommends movies based on user preferences and movie similarity.

## Project Overview

This project uses a content-based recommendation approach to suggest movies similar to a selected movie.

## Technologies Used

- Python
- Machine Learning
- Pandas
- Scikit-learn
- Streamlit
- Jupyter Notebook

## Project Files

- `Movie_Reco_preprocessing.ipynb` – Movie data preprocessing
- `Movie_recommendation.ipynb` – Recommendation model development
- `Movie_Reco_App.py` – Streamlit application
- `movies.pkl` – Processed movie data
- `similarity.pkl` – Generated similarity matrix (not included in this repository because of its large size)

### How to Run the Project

1. Clone this repository.
2. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

3. Generate the similarity matrix:

   ```bash
   python generate_similarity.py
   ```

4. Run the Streamlit application:

   ```bash
   streamlit run Movie_Reco_App.py
   ```

**Note:** The `similarity.pkl` file is generated locally and is not included in this repository because of its large size.

## Purpose

This project was developed as part of my Machine Learning learning and practical experience.