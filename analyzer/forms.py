from django import forms

class TextForm(forms.Form):
    text = forms.CharField(
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "rows": 8,
            "placeholder": "Write your text right here..."
        })
    )