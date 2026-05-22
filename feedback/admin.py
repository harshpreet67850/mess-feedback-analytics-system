from django.contrib import admin
from .models import Feedback

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_no', 'food_quality', 'cleanliness', 'staff_behavior', 'submitted_at')
    list_filter = ('submitted_at',)
    search_fields = ('name', 'roll_no')
