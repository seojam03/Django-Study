from django.forms.models import ModelForm
from django import forms
from search_restaurant.models import Restaurant, Review


REVIEW_POINT_CHOICES = (
    ('1', 1),
    ('2', 2),
    ('3', 3),
    ('4', 4),
    ('5', 5),
)


class ReviewForm(ModelForm):
    class Meta:
        model = Review
        fields = ['point', 'comment', 'restaurant']
        labels = {
            'point': '평점',
            'comment': '코멘트',
        }
        help_texts = {
            'point': '평점을 입력하세요.',
            'comment': '코멘트를 입력하세요.',
        }
        error_messages = {
            'point': {
                'max_length': '포인트는 1~5 사이의 값으로 입력해주세요.',
            },
            'comment': {
                'max_length': '코멘트는 50자 이하로 입력해주세요.',
            },
        }
        widgets = {
            'restaurant' : forms.HiddenInput(),
            'point' : forms.Select(choices=REVIEW_POINT_CHOICES)
        }


class RestaurantForm(ModelForm):
    class Meta:
        model = Restaurant
        fields = ['name', 'address', 'phone_number', 'password', 'image']
        labels = {
            'name': '음식점 이름',
            'address': '주소',
            'phone_number': '전화번호',
            'password' : '게시물 비밀번호',
            'image' : '이미지 url',
        }
        help_texts = {
            'name': '음식점 이름을 입력하세요.',
            'address': '주소를 입력하세요.',
            'phone_number': '전화번호를 입력하세요.',
            'password' : '게시물 비밀번호를 입력하세요.',
            'image' : '이미지의 url을 입력하세요.',
        }
        widgets = {
            'password' : forms.PasswordInput(),
        }

        error_messages = {
            'name': {
                'max_length': '음식점 이름은 30자 이하로 입력해주세요.',
            },
            'phone_number': {
                'max_length': '전화번호는 20자 이하로 입력해주세요.',
            },
            'password': {
                'max_length': '비밀번호는 20자 이하로 입력해주세요.',
            },
            'image': {
                'max_length': '이미지 url은 500자 이하로 입력해주세요.',
            },
        }


class RestaurantUpdateForm(RestaurantForm):
    password = forms.CharField(label='게시물 비밀번호', widget=forms.PasswordInput())

    class Meta(RestaurantForm.Meta):
        model = Restaurant
        exclude = ['password']

    def clean_password(self):
        password = self.cleaned_data['password']
        if password != self.instance.password:
            raise forms.ValidationError('비밀번호가 일치하지 않습니다.')
        return password


class RestaurantDeleteForm(RestaurantForm):
    password = forms.CharField(label='게시물 비밀번호', widget=forms.PasswordInput())

    class Meta(RestaurantForm.Meta):
        model = Restaurant
        fields = []

    def clean_password(self):
        password = self.cleaned_data['password']
        if password != self.instance.password:
            raise forms.ValidationError('비밀번호가 일치하지 않습니다.')
        return password
