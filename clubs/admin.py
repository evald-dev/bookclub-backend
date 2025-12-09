from django.contrib import admin

from clubs.models import Club


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ('name',)
    filter_horizontal = ('users',)

