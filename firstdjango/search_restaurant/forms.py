from django.forms.models import ModelForm

from search_restaurant.models import Restaurant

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
