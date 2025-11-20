from django import forms
from django.contrib.auth import get_user_model
from .models import Message

class EmployeeChoiceField(forms.ModelChoiceField):
    """Custom field to show Personnel info in dropdown."""
    def label_from_instance(self, obj):
        full_name = obj.get_full_name() or obj.username
        position = getattr(obj, 'position', '')
        department = getattr(obj, 'department', '')
        details = " - ".join(filter(None, [position, department]))
        return f"{full_name}{f' ({details})' if details else ''}"

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['recipient', 'subject', 'body']
        widgets = {
            'subject': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'موضوع پیام'}
            ),
            'body': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'متن پیام'}
            ),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        UserModel = get_user_model()
        queryset = UserModel.objects.order_by('first_name', 'last_name', 'username')
        if user and user.is_authenticated:
            queryset = queryset.exclude(pk=user.pk)
        self.fields['recipient'] = EmployeeChoiceField(
            queryset=queryset,
            widget=forms.Select(attrs={'class': 'form-select'}),
            label="گیرنده",
        )
