from django.contrib import admin
from .models import Restaurant, MenuItem


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cuisine', 'rating', 'delivery_time', 'delivery_fee', 'is_active')
    list_filter = ('cuisine', 'is_active')
    search_fields = ('name', 'cuisine')
    inlines = [MenuItemInline]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'category', 'price', 'is_veg', 'available')
    list_filter = ('category', 'is_veg', 'available', 'restaurant')
    search_fields = ('name',)
