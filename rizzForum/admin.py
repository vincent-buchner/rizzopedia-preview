from django.contrib import admin

from .models import EntryWord

@admin.register(EntryWord)
class EntryWordAdmin(admin.ModelAdmin):

    list_display = ['token', 'tokenLength', 'rizzProbability', 'noRizzProbability']
