from django import forms

class XYZForm(forms.Form):
    x = forms.FloatField(label="x", required=True)
    y = forms.FloatField(label="y", required=True)
    z = forms.FloatField(label="z", required=True)
