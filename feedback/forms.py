from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name', 'roll_no', 'food_quality', 'cleanliness', 'staff_behavior', 'comments']
