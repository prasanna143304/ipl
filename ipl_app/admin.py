from django.contrib import admin
from .models import Match, Delivery  # Only the models you have

# Register models for admin panel
admin.site.register(Match)
admin.site.register(Delivery)
