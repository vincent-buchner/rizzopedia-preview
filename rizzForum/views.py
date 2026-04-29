from django.shortcuts import render
from django.views.generic import TemplateView
from .models import EntryWord
from django.core.exceptions import ObjectDoesNotExist
import decimal

class HomeView(TemplateView):
    template_name = 'home.html'

def analyze(request):

    try:
        # Gets rizz from request
        rizzSentence = request.GET["rizz-sentence"]

    except:

        # If null, return error
        return render(request, 'error.html')

    # If the sentence is too long, redirect to error page
    if len(rizzSentence) > 250:
        return render(request, 'error.html')
    
    # Open the no-no words file
    with open("static/text/unallowed_profanity.txt") as file:

        # Store the bad words
        bad_words = file.readlines()

    # Otherwise, split the sentence up into separate words
    wordsList = rizzSentence.split(' ')

    # Set up sum of rizz and no rizz
    rizz, noRizz, counter = decimal.Decimal(0.0), decimal.Decimal(0.0), 0

    # For each word in the list, clean it
    for word in wordsList:

        # Get only the alphabetical letters
        word = ''.join(char for char in word if char.isalpha())

        # Convert to lowercase
        word = word.lower()

        # If the word is not empty and it meets the require length
        if word != '' and len(word) >= 3:
            
            # Try and make query to database
            try:
                
                # If the given word is a forbidden word, raise an error
                if word in bad_words:

                    # Define context
                    context = {
                    "sentence": rizzSentence,
                    "sentenceLength": len(rizzSentence),
                    "rizz": 0,
                    "noRizz": 0,
                    "numberOfTokens": str(counter)
                    }

                    # Send an error
                    return render(request, 'error.html', context)

                # Attempt to get word
                word = EntryWord.objects.get(token=f"{word}")

                # If a word is gotten, add the rizz score to the sum of rizz
                rizz += word.rizzProbability
                
                # If a word is gotten, add the no rizz score to the sum of no rizz
                noRizz += word.noRizzProbability

                counter += 1

            # If the query is not successful, add the average to the no rizz
            except ObjectDoesNotExist:

                counter += 1
                
                # Add nothing at all

                # Adding the average amount of no rizz
                # rizz += (rizz + noRizz) / decimal.Decimal(counter)

    ###########################################
    # Determines which page will get loaded
    ###########################################

        context = {
        "sentence": rizzSentence,
        "sentenceLength": len(rizzSentence),
        "rizz": rizz,
        "noRizz": noRizz,
        "numberOfTokens": str(counter)
        }

    # If the rizz score is closer to zero, it's rizz
    if rizz > noRizz:
        return render(request, 'rizz.html', context)

    # If the no rizz score is closer to zero, it's no rizz
    if rizz <= noRizz:
        return render(request, 'no-rizz.html', context)

    # Catch an other errors
    return render(request, 'error.html', context)


# class AnalyzeView(TemplateView):

#     template_name = "rizz.html"

#     def get_context_data(self, **kwargs):
#         # Default: setups the context for the GET request?
#         context = super().get_context_data(**kwargs)

#         # Get parameter data(aka the sentence)
#         rizzSentence = self.request.GET.get("rizz-sentence")

#         # If the sentence is too long
#         if len(rizzSentence) > 250:

#             # Set too_long equal to True
#             context["too_long"] = True

#             return context

#         # Sets context[sentence] field to the sentence
#         context["sentence"] = rizzSentence

#         return context

