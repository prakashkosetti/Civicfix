from django import forms
from .models import Complaint, Update
class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ["category","priority","title","description","location","photo","latitude","longitude"]
        widgets = {"latitude": forms.HiddenInput(), "longitude": forms.HiddenInput()}
class UpdateForm(forms.ModelForm):
    class Meta:
        model = Update
        fields = ["status","remark"]
