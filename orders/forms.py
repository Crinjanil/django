from django import forms
from .models import Application, Review


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["course", "desired_start_date", "payment_method"]
        widgets = {
            "desired_start_date": forms.DateInput(
                attrs={"type": "date"}, format="%Y-%m-%d"
            ),
        }


class ReviewForm(forms.ModelForm):
    rating = forms.ChoiceField(
        choices=[
            (1, "★☆☆☆☆ (1)"),
            (2, "★★☆☆☆ (2)"),
            (3, "★★★☆☆ (3)"),
            (4, "★★★★☆ (4)"),
            (5, "★★★★★ (5)"),
        ],
        widget=forms.RadioSelect,
        label="Оценка",
    )

    class Meta:
        model = Review
        fields = ["rating", "comment"]
        widgets = {
            "comment": forms.Textarea(attrs={"rows": 4}),
        }
