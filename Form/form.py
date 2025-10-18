from django import forms
from .models import FormSubmission

class PersonalInfoForm(forms.ModelForm):
    class Meta:
        model = FormSubmission
        fields = ['title', 'first_name', 'last_name', 'national_code','email', 'mobile', 'birth_date', 'gender']

        widgets = {
            'title': forms.Select(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control','placeholder': 'Enter your first name',}),
            'last_name': forms.TextInput(attrs={'class': 'form-control','placeholder': 'Enter your last name',}),
            'national_code': forms.TextInput(attrs={'class': 'form-control','placeholder': '0123456789'}),
            'birth_date': forms.DateInput(attrs={'class': 'form-control','type': 'date'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control','placeholder': 'Enter your email',}),
            'mobile': forms.TextInput(attrs={'class': 'form-control','placeholder': '09121111111'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].required = True
            self.fields[field].widget.attrs['class'] = 'form-control'

class AddressInfoForm(forms.ModelForm):
    class Meta:
        model = FormSubmission
        fields = ['province', 'city', 'address', 'postal_code']

        widgets = {
            'province': forms.Select(attrs={'class': 'form-control'}),
            'city': forms.Select(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control','rows': 3,'placeholder': 'Enter your address',}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control','placeholder': '1234567890'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].required = True
            self.fields[field].widget.attrs['class'] = 'form-control'

class EducationCareerForm(forms.ModelForm):
    class Meta:
        model = FormSubmission
        fields = ['education', 'major', 'work_experience', 'skills','resume', 'job_history', 'agree_to_terms']

        widgets = {
            'education': forms.Select(attrs={'class': 'form-control'}),
            'major': forms.TextInput(attrs={'class': 'form-control','placeholder': 'Enter your major',}),
            'work_experience': forms.NumberInput(attrs={'class': 'form-control','min': '0','max': '50'}),
            'job_history': forms.Textarea(attrs={'class': 'form-control','rows': 4,'placeholder': 'Enter your job history',}),
            'skills': forms.Textarea(attrs={'class': 'form-control','rows': 3,'placeholder': 'Enter your skills',}),
            'resume': forms.FileInput(attrs={'class': 'form-control','accept': '.pdf,.doc,.docx'}),
            'agree_to_terms': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'project_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your project title'}),
            'project_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Enter your project description'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        required_fields = ['education', 'major', 'work_experience', 'skills', 'agree_to_terms']
        for field in required_fields:
            if field in self.fields:
                self.fields[field].required = True
        for field in self.fields:
            if not isinstance(self.fields[field].widget, forms.CheckboxInput):
                self.fields[field].widget.attrs['class'] = 'form-control'