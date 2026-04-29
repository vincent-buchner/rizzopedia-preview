from csv import DictReader

from django.core.management import BaseCommand

from rizzForum.models import EntryWord

ALREADY_LOADED_ERROR_MESSAGE = """
If you need to reload the pet data from the CSV file,
first delete the db.sqlite3 file to destroy the database.
Then, run `python manage.py migrate for a new empty
database with tables
"""

class Command(BaseCommand):

    # If the user types help, this message appears
    help = "Loads data from load_empty_word.py into our Entry Word model"

    # Command method: Gets called when command is ran
    def handle(self, *args, **options):
        
        # If the words are already loaded, 
        if EntryWord.objects.exists():
            print("Words already loaded...exiting.")
            print(ALREADY_LOADED_ERROR_MESSAGE)
            return

        # Otherwise, create the data in the model
        print("Loading list of words...")
        for row in DictReader(open('./Excel/entry-word-data.csv')):

            # Create the object
            word = EntryWord()

            # Loads the token
            word.token = row['Word']

            # Loads no rizz probability
            word.noRizzProbability = row['noRizzLog']

            # Loads rizz probability
            word.rizzProbability = row['rizzLog']

            # Loads length
            word.tokenLength = row['length']

            # Saves and creates
            word.save()

        