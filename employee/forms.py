
from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['firstname', 'lastname', 'email', 'position', 'salary']  
        widgets = {
            'firstname' : forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'First Name'
            }),
            'lastname' : forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'Last Name'
            }),
            'email' : forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'Email'
            }),
            'position' : forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'Position'
            }),
            'salary' : forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'Salary'
            })
        }
            