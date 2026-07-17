from django import forms

class InfoForm(forms.Form):
    name = forms.CharField(
        label="Info",
        max_length=100
    )