from django import forms
from .models import FormSubmission

class PersonalInfoForm(forms.ModelForm):
    class Meta:
        model = FormSubmission
        fields = ['title', 'first_name', 'last_name', 'national_code', 'email', 'mobile', 'birth_date', 'gender']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # فیلدهای Select2 single
        select_fields = ['title', 'gender']
        for field_name in select_fields:
            if field_name in self.fields:
                self.fields[field_name].widget = forms.Select(
                    attrs={
                        'class': 'form-control select2-single',
                        'data-placeholder': f'Select {field_name.replace("_", " ")}'
                    },
                    choices=self.fields[field_name].choices
                )

        for field_name, field in self.fields.items():
            if field_name not in select_fields:
                if not isinstance(field.widget, forms.CheckboxInput):
                    field.widget.attrs['class'] = 'form-control'
                field.required = True


class AddressInfoForm(forms.ModelForm):
    class Meta:
        model = FormSubmission
        fields = ['province', 'city', 'address', 'postal_code']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # فیلدهای Select2 single
        select_fields = ['province', 'city']
        for field_name in select_fields:
            if field_name in self.fields:
                self.fields[field_name].widget = forms.Select(
                    attrs={
                        'class': 'form-control select2-single',
                        'data-placeholder': f'Select {field_name.replace("_", " ")}'
                    },
                    choices=self.fields[field_name].choices
                )
        for field_name, field in self.fields.items():
            if field_name not in select_fields:
                if not isinstance(field.widget, forms.CheckboxInput):
                    field.widget.attrs['class'] = 'form-control'
                field.required = True


class EducationCareerForm(forms.ModelForm):
    # برای major (آپشن‌های از پیش تعریف شده)
    MAJOR_CHOICES = [
        ('computer_science', 'Computer Science'),
        ('electrical_engineering', 'Electrical Engineering'),
        ('mechanical_engineering', 'Mechanical Engineering'),
        ('civil_engineering', 'Civil Engineering'),
        ('business_administration', 'Business Administration'),
        ('medicine', 'Medicine'),
        ('law', 'Law'),
        ('architecture', 'Architecture'),
        ('other', 'Other'),
    ]

    major = forms.ChoiceField(
        choices=MAJOR_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control select2-single',
            'data-placeholder': 'Select your major'
        }),
        required=True
    )

    # برای skills
    SKILLS_CHOICES = [
        ('python', 'Python'),
        ('django', 'Django'),
        ('javascript', 'JavaScript'),
        ('react', 'React'),
        ('vue', 'Vue.js'),
        ('html_css', 'HTML/CSS'),
        ('sql', 'SQL'),
        ('docker', 'Docker'),
        ('git', 'Git'),
        ('aws', 'AWS'),
        ('linux', 'Linux'),
        ('project_management', 'Project Management'),
        ('team_leadership', 'Team Leadership'),
        ('communication', 'Communication'),
    ]

    skills = forms.MultipleChoiceField(
        choices=SKILLS_CHOICES,
        widget=forms.SelectMultiple(attrs={
            'class': 'form-control select2-multiple',
            'data-placeholder': 'Select your skills'
        }),
        required=True
    )

    class Meta:
        model = FormSubmission
        fields = ['education', 'major', 'work_experience', 'skills', 'resume', 'job_history', 'agree_to_terms',
                  'status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # education با Select2
        if 'education' in self.fields:
            self.fields['education'].widget = forms.Select(
                attrs={
                    'class': 'form-control select2-single',
                    'data-placeholder': 'Select education level'
                },
                choices=self.fields['education'].choices
            )

        # status با Select2
        if 'status' in self.fields:
            self.fields['status'].widget = forms.Select(
                attrs={
                    'class': 'form-control select2-single',
                    'data-placeholder': 'Select status'
                },
                choices=self.fields['status'].choices
            )

        text_fields = ['work_experience', 'job_history']
        for field_name in text_fields:
            if field_name in self.fields:
                self.fields[field_name].widget.attrs['class'] = 'form-control'

        if 'resume' in self.fields:
            self.fields['resume'].widget.attrs['class'] = 'form-control'

        if 'agree_to_terms' in self.fields:
            self.fields['agree_to_terms'].widget.attrs['class'] = 'form-check-input'

        required_fields = ['education', 'major', 'work_experience', 'skills', 'agree_to_terms','status']
        for field_name in required_fields:
            if field_name in self.fields:
                self.fields[field_name].required = True

    def clean_skills(self):
        # تبدیل لیست مهارت‌ها به رشته متنی برای ذخیره در دیتابیس
        skills = self.cleaned_data.get('skills', [])
        return ', '.join(skills)