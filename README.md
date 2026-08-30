# AI Recommendation Logic

## Project 3 - Tech Stack Recommender

This project is a simple AI-based recommendation system developed as part of the DecodeLabs Artificial Intelligence Industrial Training Program.

The system recommends suitable career paths based on the skills entered by the user.

## 🎯 Project Goal

The goal of this project is to build a content-based recommendation system that:

- Takes user skills as input
- Converts text into numerical vectors using TF-IDF
- Compares user skills with career-role skills
- Calculates similarity using Cosine Similarity
- Sorts the recommendations by similarity score
- Displays the Top 3 career recommendations

## 🧠 How It Works

The recommendation pipeline follows four main steps:

1. Ingestion
2. Scoring
3. Sorting
4. Filtering

### 1. Ingestion

The user enters at least three skills.

Example:

```text
Python, Cloud, Automation
