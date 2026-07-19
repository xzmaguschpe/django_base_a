from django import forms

class InfoForm(forms.Form):
    info = forms.CharField(
        label="Info",
        max_length=100
    )