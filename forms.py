from django import forms
from .models import AadharDetails


class AadharInfo(forms.ModelForm):
    class mets:
        model=Aadhardetails

    