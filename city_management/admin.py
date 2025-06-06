from django.contrib import admin
from .models import City, CityDatabaseConfig

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name', 'has_db_config')
    search_fields = ('name',)

    def has_db_config(self, obj):
        return hasattr(obj, 'db_config')
    has_db_config.boolean = True
    has_db_config.short_description = 'Has DB Config'

@admin.register(CityDatabaseConfig)
class CityDatabaseConfigAdmin(admin.ModelAdmin):
    list_display = ('city', 'db_name', 'db_host', 'db_port')
    search_fields = ('city__name', 'db_name', 'db_host')
    list_filter = ('db_engine',)