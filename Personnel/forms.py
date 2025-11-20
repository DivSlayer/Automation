from django import forms
from django.contrib.auth.forms import PasswordChangeForm, UserCreationForm

from Personnel.models import Personnel


class BasePersonnelCreationForm(UserCreationForm):
    class Meta:
        model = Personnel
        fields = [
            'username',
            'personnel_code',
            'first_name',
            'last_name',
            'email',
            'mobile',
            'department',
            'position',
            'address',
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'mobile': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        text_inputs = ['username', 'personnel_code']
        for field in text_inputs:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})


class SelfRegistrationForm(BasePersonnelCreationForm):
    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_active = True
        user.is_approved = False
        if commit:
            user.save()
        return user


class StaffCreatePersonnelForm(BasePersonnelCreationForm):
    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_active = True
        user.is_approved = True
        user.must_change_password = True
        if commit:
            user.save()
        return user


class ForcedPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


