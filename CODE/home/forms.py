from django import forms
from django.contrib.auth.hashers import make_password
from .models import userProfile
import re

class UserProfileForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'పాస్‌వర్డ్ నమోదు చేయండి'
        }),
        label="పాస్‌వర్డ్"
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'పాస్‌వర్డ్ నిర్ధారించండి'
        }),
        label="పాస్‌వర్డ్ నిర్ధారణ"
    )

    class Meta:
        model = userProfile
        fields = ['name', 'email', 'password', 'confirm_password', 'mobile', 'profile_photo']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'పూర్తి పేరు నమోదు చేయండి'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'ఈమెయిల్ చిరునామా నమోదు చేయండి'
            }),
            'mobile': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'మొబైల్ నంబర్ నమోదు చేయండి'
            }),
            'profile_photo': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }

    # ✅ Name Validation
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not re.match(r'^[A-Za-z\s]+$', name):
            raise forms.ValidationError("పేరు అక్షరాలు మరియు ఖాళీలతో మాత్రమే ఉండాలి")
        return name

    # ✅ Email Validation
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if userProfile.objects.filter(email=email).exists():
            raise forms.ValidationError("ఈ ఈమెయిల్ ఇప్పటికే నమోదు అయింది")
        return email

    # ✅ Mobile Validation
    def clean_mobile(self):
        mobile = self.cleaned_data.get('mobile')

        if not mobile.isdigit():
            raise forms.ValidationError("మొబైల్ నంబర్ సంఖ్యలతో మాత్రమే ఉండాలి")

        if len(mobile) < 10 or len(mobile) > 15:
            raise forms.ValidationError("మొబైల్ నంబర్ 10 నుండి 15 అంకెల మధ్య ఉండాలి")

        if userProfile.objects.filter(mobile=mobile).exists():
            raise forms.ValidationError("ఈ మొబైల్ నంబర్ ఇప్పటికే నమోదు అయింది")

        return mobile

    # ✅ Password Match Validation
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("పాస్‌వర్డ్‌లు సరిపోలలేదు")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        raw_password = self.cleaned_data["password"]
        hashed_password = make_password(raw_password)
        user.password = hashed_password
        user.confirm_password = hashed_password

        if commit:
            user.save()

        return user
