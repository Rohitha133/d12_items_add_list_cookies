from django import forms

class AddItemForm(forms.Form):
    itemname=forms.CharField()
    qty=forms.IntegerField()