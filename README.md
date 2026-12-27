# Movie Dashboard
Assalam o alaikum. This is my movie dashboard, built with Python, Pandas, Matplotlib, Seaborn and Streamlit. I used The Movies Dataset from Kaggle, which has about 45,000 movies. I chose movies because I enjoy watching movies and wanted to know what makes one successful.

The data needed cleaning. I removed duplicates, converted text to numbers and dates, and treated zero budget or revenue as missing. I only kept ratings for movies with at least 10 votes.

At the top are cards showing the number of records and the average, highest and lowest rating.

The first section compares genres using a pie chart, count plot and bar chart. Next, the histogram, box plot and violin plot show how ratings are spread. The scatter plot and heatmap show how the numbers relate to each other. Finally, the line and area charts show changes over the years.

In the sidebar I can filter by date, category, number range and language, or search by title. Every chart updates together, and this button resets everything.

My main findings are:
Heatmap, budget and revenue: strongly related / weakly related / not related
Box plot, line furthest right and furthest left: Documentary / Drama / Comedy / Action / Horror
Count plot, two longest bars: Drama / Comedy / Action / Documentary
Area chart, steep rise begins after about: 1920 / 1950 / 1990

Thank you.
An interactive Streamlit dashboard exploring movie genres, ratings, budgets and revenue.

## How to install and run
    pip install -r requirements.txt
    python -m streamlit run app.py

## Dataset
The Movies Dataset by Rounak Banik, file `data/movies_metadata.csv`, originally from TMDB.
Link: https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset
License: [copy from the Kaggle page]

## Data cleaning
- Removed duplicate rows and duplicate movie IDs.
- Converted budget, revenue, popularity, runtime and release date to proper types.
- Treated zero budget, revenue, popularity and runtime as missing.
- Ignored