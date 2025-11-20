from django import forms
from .models import Message
from django.contrib.auth.models import User

# Custom field to show Personnel info in dropdown
class EmployeeChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        if hasattr(obj, 'personnel'):
            return f"{obj.get_full_name()} - {obj.personnel.position}"
        return obj.get_full_name() or obj.username

class MessageForm(forms.ModelForm):
    recipient = EmployeeChoiceField(
        queryset=User.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="گیرنده"
    )
    class Meta:
        model = Message
        fields = ['recipient', 'subject', 'body']
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }