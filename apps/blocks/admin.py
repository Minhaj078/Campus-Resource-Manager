from django.contrib import admin
from .models import CampusBlock
@admin.register(CampusBlock)
class CampusBlockAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'block_type', 'total_floors', 'is_active']
    list_filter = ['block_type', 'is_active']
    search_fields = ['name', 'code']
