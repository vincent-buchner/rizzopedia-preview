from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

class EntryWord(models.Model):

    # token
    token = models.CharField(max_length=250)

    # rizzProb
    rizzProbability = models.DecimalField(decimal_places=5, max_digits=10)

    # noRizzProb
    noRizzProbability = models.DecimalField(decimal_places=5, max_digits=10)

    # token length
    tokenLength = models.IntegerField(validators=[
        MaxValueValidator(250),
        MinValueValidator(3)
    ])
