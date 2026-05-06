from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Post

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'bio')

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content', 'english_meaning']
        widgets = {
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'What is on your mind?'}),
            'english_meaning': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'English meaning (optional)'}),
        }