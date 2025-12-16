from django.contrib import admin
from .models import Contact, Review, Main, UniqueText, PageContent

@admin.register(Main)
class MainAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)

@admin.register(UniqueText)
class UniqueTextAdmin(admin.ModelAdmin):
    list_display = ('title', 'desc')
    search_fields = ('title', 'desc')

@admin.register(PageContent)
class PageContentAdmin(admin.ModelAdmin):
    list_display = ('page', 'title')
    search_fields = ('title',)

admin.site.register(Contact)
admin.site.register(Review)
