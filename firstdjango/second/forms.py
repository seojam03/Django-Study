from django.forms.models import ModelForm
from second.models import Post

class PostForm(ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        labels = {
            'title': '제목',
            'content': '내용',
        }
        help_texts = {
            'title': '제목을 입력하세요.',
            'content': '내용을 입력하세요.',
        }
        error_messages = {
            'title': {
                'max_length': '제목은 30자 이하로 입력해주세요.',
            },
        }

# from django import forms

# class PostForm(forms.Form):
#     title = forms.CharField(label='제목', max_length=100)
#     content = forms.CharField(label='내용', widget=forms.Textarea)