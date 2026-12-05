
import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load the cleaned movie dataset
ds = pd.read_csv("cleaned_data.csv")

# Convert movie tags into numerical vectors
cv = CountVectorizer(max_features=5000, stop_words="english")
vector = cv.fit_transform(ds["tags"]).toarray()

# Calculate cosine similarity
similarity = cosine_similarity(vector)

# Save the files
pickle.dump(ds, open("movies.pkl", "wb"))
pickle.dump(similarity, open("similarity.pkl", "wb"))

print("Movie data and similarity matrix generated successfully!")
