from django import forms
from .models import Item, ContactMessage


class ItemForm(forms.ModelForm):

    class Meta:
        model = Item

        exclude = ['user', 'created_at']

        widgets = {
            'date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }


class ContactForm(forms.ModelForm):

    class Meta:
        model = ContactMessage

        fields = [
            'name',
            'email',
            'subject',
            'message'
        ]