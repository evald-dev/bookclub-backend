from django.contrib import admin

from books.models import Book, Genre, Author

admin.site.register(Genre)
admin.site.register(Author)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title',)
    filter_horizontal = ('genres',)

