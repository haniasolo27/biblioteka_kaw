from django.contrib import admin

from .models import Roastery, Coffee

@admin.register(Roastery) #pokaz ten model w panelu admina
class RoasteryAdmin(admin.ModelAdmin):
    list_display = ['name','city'] #kolumny na liście
    search_fields = ['name'] #po czym szuka wyszukiwarka

@admin.register(Coffee)
class CoffeeAdmin(admin.ModelAdmin):
    list_display = ['name', 'roastery', 'roast_level', 'origin_country', 'on_shelf', 'is_favorite']
    list_filter = ['roastery', 'roast_level', 'origin_country', 'on_shelf', 'is_favorite'] #filtry z boku
    search_fields = ['name','roastery__name']
