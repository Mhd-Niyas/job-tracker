from django.contrib import admin

from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("role", "company", "status", "applied_date", "user")
    list_filter = ("status",)
    search_fields = ("company", "role")