from django import forms
import re

class SMSForm(forms.Form):
    phone_number = forms.CharField(
        label='Recipient Phone Number',
        max_length=15,
        widget=forms.TextInput(attrs={'placeholder': '+639123456789'})
    )
    message = forms.CharField(
        label='Message',
        widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Type your message here...'})
    )

    def clean_phone_number(self):
        phone = self.cleaned_data['phone_number']
        if not re.match(r'^\+[1-9]\d{1,14}$', phone):
            raise forms.ValidationError(
                "Invalid phone number. Use format: +639123456789."
            )
        return phone

    def clean_message(self):
        message = self.cleaned_data['message']
        if not message.strip():
            raise forms.ValidationError("Message cannot be empty.")
        return message