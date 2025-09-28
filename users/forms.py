from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model

user = get_user_model()

class UserCreationForm(UserCreationForm):
  email = forms.EmailField(required=True)

  class Meta:
    model = user
    fields = ['first_name', 'last_name', 'username', 'email', 'password1', 'password2']
    labels = {
      'password1': 'Password',
      'password2': 'Confirm Password' 
    }

  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    for field in self.fields.values():
      field.help_text = None
