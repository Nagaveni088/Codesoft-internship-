import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
data = pd.read_csv("movies.csv")

# Convert genre text to numbers
cv = CountVectorizer()
genre_matrix = cv.fit_transform(data['genre'])

# Calculate similarity
similarity = cosine_similarity(genre_matrix)

# Recommendation function
def recommend(movie_name):
    index = data[data['movie_name'] == movie_name].index[0]
    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("Recommended Movies:")
    for i in scores[1:6]:
        print(data.iloc[i[0]]['movie_name'])

# Test the system
recommend("Avengers")