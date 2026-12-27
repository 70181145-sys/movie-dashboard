# Movie Data Dashboard
An interactive Streamlit dashboard exploring movie genres, ratings, budgets and revenue.
Project for Exploratory Data Analysis.

## Links
- GitHub: https://github.com/70181145-sys/movie-dashboard
- Live dashboard (AWS): http://16.179.69.145:8501

## How to install and run
    pip install -r requirements.txt
    python -m streamlit run app.py

## Dataset
The Movies Dataset by Rounak Banik, file `data/movies_metadata.csv`, originally from TMDB.
Source: https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset
License: [copy from the Kaggle page]

## Data cleaning
- Removed duplicate rows and duplicate movie IDs.
- Converted budget, revenue, popularity, runtime and release date to proper types.
- Treated zero budget, revenue, popularity and runtime as missing.
- Ignored ratings for movies with fewer than 10 votes.
- Took the first listed genre and country as the main one.

## Features
- 10 charts: pie, histogram, line, bar, scatter, box, heatmap, area, count and violin.
- KPI cards for record count and average, highest and lowest values.
- Filters for date, category, number range, multiple values and keyword search, with reset.

## Main insights
1. [Your insight from the heatmap]
2. [Your insight from the box plot]
3. [Your insight from the count plot]
4. [Your insight from the area chart]