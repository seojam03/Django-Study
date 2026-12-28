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
        fields = ['name', 'address', 'phone_number']
        labels = {
            'name': '음식점 이름',
            'address': '주소',
            'phone_number': '전화번호',
        }
        help_texts = {
            'name': '음식점 이름을 입력하세요.',
            'address': '주소를 입력하세요.',
            'phone_number': '전화번호를 입력하세요.',
        }
        error_messages = {
            'name': {
                'max_length': '음식점 이름은 30자 이하로 입력해주세요.',
            },
            'phone_number': {
                'max_length': '전화번호는 20자 이하로 입력해주세요.',
            },
        }
