from django import forms 
from .models import VisitRequest, ContactMessage
class VisitRequestForm(forms.ModelForm):
    class Meta:
        model = VisitRequest
        fields = ['preferred_date', 'name', 'email', 'phone', 'message']
        widgets = {'name': forms.TextInput(attrs={'placeholder': 'Your full name', 'autocomplete': 'name',}),
                   'email':forms.EmailInput(attrs={'placeholder': 'you@example.com', 'autocomplete': 'email',}),
                   'phone':forms.TextInput(attrs={'placeholder': '+91 98473 88764', 'autocomplete': 'tel',}),
                   'message':forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell us about your preferred visit dates, time, or any questions about this property'}),}

class ContactForm(forms.ModelForm):
        class Meta:
            model = ContactMessage
            fields = ['name', 'email', 'phone', 'subject', 'message']
            widgets = {'name': forms.TextInput(attrs={'placeholder': 'Your full name', 'autocomplete': 'name',}),
                       'email':forms.EmailInput(attrs={'placeholder': 'you@example.com', 'autocomplete': 'email',}),
                       'phone':forms.TextInput(attrs={'placeholder': '+91 98473 88764', 'autocomplete': 'tel',}),
                       'subject':forms.TextInput(attrs={'placeholder': 'What is your enquiry about ?',}),
                       'message':forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell us how can we help you? '}),}
                       

