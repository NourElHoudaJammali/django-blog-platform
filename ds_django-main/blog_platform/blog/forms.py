from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'image', 'tags']
        widgets = {
            'tags': forms.TextInput(attrs={'data-role': 'tagsinput'}),  # For nice tag display
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']