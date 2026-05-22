from django.shortcuts import render
from .models import Feedback

def feedback_form(request):
    if request.method == "POST":
        # Form data fetch karo
        name = request.POST.get("name")
        roll_no = request.POST.get("roll_no")
        food_quality = request.POST.get("food_quality")
        cleanliness = request.POST.get("cleanliness")
        staff_behavior = request.POST.get("staff_behavior")
        comments = request.POST.get("comments")

        # Save in database
        Feedback.objects.create(
            name=name,
            roll_no=roll_no,
            food_quality=food_quality,
            cleanliness=cleanliness,
            staff_behavior=staff_behavior,
            comments=comments
        )

        # Success message template ko send karo
        return render(request, "feedback/feedback_form.html", {"success": True})

    return render(request, "feedback/feedback_form.html")
