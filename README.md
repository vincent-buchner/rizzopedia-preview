> This is a public preview of an app I made in 2022, named Rizzopedia. The original repo is private, but I wanted to share
> a version of it here for visibility. It was live for about 22 days until I took down (didn't want to pay for Railway hosting), so
> now a version of it can live here. I don't expect it to work right out of the gate, but everything should be here to get it hosted
> again.

# Rizzopedia

[![Rizzopedia demo](https://img.youtube.com/vi/2ANZHLfLJFQ/0.jpg)](https://youtu.be/2ANZHLfLJFQ)

A gag web app that analyzes whether a sentence has rizz. Enter a pickup line or any sentence and get a verdict (rizz or no rizz). Trained using text sentiment analysis on "real-world" data.

## How it works

Each word in the submitted sentence is looked up in a database of tokens, each carrying a log-probability score for "rizz" and "no rizz" derived from a Naive Bayes model. The scores are summed across all recognized words and the higher cumulative score wins.

## Stack

- **Backend:** Django 4.1.5, Python 3.10
- **Database:** SQLite, populated from `Excel/entry-word-data.csv`
- **Serving:** Gunicorn + WhiteNoise for static files
- **Hosting:** Railway

## Local setup

1. Clone the repo and create a virtual environment:

   ```bash
   python -m venv env
   source env/bin/activate
   pip install -r requirements.txt
   ```

2. Set the required environment variables (or use a `.env` file):

   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ```

3. Run migrations and seed the word database:

   ```bash
   python manage.py migrate
   python manage.py load_entry_words
   ```

4. Start the dev server:

   ```bash
   python manage.py runserver
   ```

5. Note: You will need to have values stored in the profanity filter.

## Deploying (Railway)

Set `SECRET_KEY` and `DEBUG` as environment variables in your Railway project. The `Procfile` handles the rest:

```
web: gunicorn rizzopedia.wsgi
```
