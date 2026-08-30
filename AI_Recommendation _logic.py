import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


import os

base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "raw_skills.csv")
df = pd.read_csv(csv_path)


# Get user input
user_input = input("\nEnter at least 3 skills separated by commas: ")

user_skills = user_input.split(",")

user_skills = [skill.strip() for skill in user_skills]


# Check minimum 3 skills
if len(user_skills) < 3:
    print("Please enter at least 3 skills.")
    exit()


# Create user profile
user_text = " ".join(user_skills)

print("\nYour skills:", user_skills)


# Combine user profile with job skills
documents = [user_text] + df["skills"].tolist()


# Convert text into TF-IDF vectors
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(documents)


# Separate user vector and career vectors
user_vector = tfidf_matrix[0]

item_vectors = tfidf_matrix[1:]


# Calculate cosine similarity
scores = cosine_similarity(user_vector, item_vectors)[0]


# Add scores to dataset
df["similarity"] = scores


# Sort from highest to lowest
df = df.sort_values(by="similarity", ascending=False)


# Select Top 3
top_3 = df.head(3)


# Display recommendations
print("\nRecommended Career Paths:")
print("-------------------------")

for index, row in top_3.iterrows():
    print(f"{row['role']} - Similarity: {row['similarity']:.2f}")