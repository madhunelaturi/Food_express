from django.db import models
from django.urls import reverse


class Restaurant(models.Model):
    name = models.CharField(max_length=150)
    cuisine = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True)
    address = models.CharField(max_length=255, blank=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.5)
    delivery_time = models.CharField(max_length=50, default='30-40 min')
    delivery_fee = models.DecimalField(max_digits=5, decimal_places=2, default=2.99)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('restaurants:detail', args=[self.pk])

    @property
    def categories(self):
        return (
            self.menu_items.filter(available=True)
            .values_list('category', flat=True)
            .distinct()
        )


class MenuItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, related_name='menu_items', on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    category = models.CharField(max_length=50, default='Main')
    is_veg = models.BooleanField(default=False)
    image_url = models.URLField(blank=True)
    available = models.BooleanField(default=True)

    class Meta:
        ordering = ['category', 'name']

    def __str__(self):
        return f'{self.name} ({self.restaurant.name})'
