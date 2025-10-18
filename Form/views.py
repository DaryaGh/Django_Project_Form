from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from Form.choices import *
from Form.form import EducationCareerForm, AddressInfoForm, PersonalInfoForm
from Form.models import FormSubmission
from Form.validators import validate
from datetime import datetime

def form_create(request):

    if 'form_data' not in request.session:
        request.session['form_data'] = {}
        request.session.modified = True

    current_step = request.GET.get('step', 'personal')

    if request.method == 'POST':

        title_values = ",".join([choice[0] for choice in TITLE_CHOICES])
        gender_values = ",".join([choice[0] for choice in GENDER_CHOICES])
        education_values = ",".join([choice[0] for choice in EDUCATION_CHOICES])
        city_values = ",".join([choice[0] for choice in CITY_CHOICES])
        province_values = ",".join([choice[0] for choice in PROVINCE_CHOICES])

        if current_step == 'personal':
            form = PersonalInfoForm(request.POST)
            rules = {
                'title': ['required', f'in:{title_values}'],
                'first_name': ['required', 'min:3', 'max:50'],
                'last_name': ['required', 'min:3', 'max:50'],
                'national_code': ['required', 'national_code'],
                'email': ['required', 'email'],
                'mobile': ['required', 'phone'],
                'birth_date': ['required', 'past_date'],
                'gender': ['required', f'in:{gender_values}'],
            }
            errors = validate(request.POST, rules)
            form.errors.clear()

            if not errors and form.is_valid():
                cleaned_data = form.cleaned_data.copy()

                if cleaned_data.get('birth_date'):
                    cleaned_data['birth_date'] = cleaned_data['birth_date'].isoformat()

                request.session['form_data'].update(cleaned_data)
                request.session.modified = True
                return redirect('/Form/?step=address')
            else:
                for field, error in errors.items():
                    form.add_error(field, error)

        elif current_step == 'address':
            form = AddressInfoForm(request.POST)

            rules = {
                'province': ['required', f'in:{province_values}'],
                'city': ['required', f'in:{city_values}'],
                'address': ['required', 'min:10'],
                'postal_code': ['required', 'digit', 'min:10', 'max:10'],
            }
            errors = validate(request.POST, rules)
            form.errors.clear()

            if not errors and form.is_valid():
                cleaned_data = form.cleaned_data.copy()
                request.session['form_data'].update(cleaned_data)
                request.session.modified = True
                return redirect('/Form/?step=education')
            else:
                for field, error in errors.items():
                    form.add_error(field, error)

        elif current_step == 'education':
            form = EducationCareerForm(request.POST, request.FILES)

            rules = {
                'education': ['required', f'in:{education_values}'],
                'major': ['required'],
                'work_experience': ['required', 'between:0,50'],
                'skills': ['required', 'min:5'],
                'agree_to_terms': ['required'],
            }

            errors = validate(request.POST, rules)
            form.errors.clear()

            if not errors and form.is_valid():
                try:
                    all_data = request.session['form_data'].copy()

                    # تبدیل تاریخ از string به date object
                    if all_data.get('birth_date'):
                        all_data['birth_date'] = datetime.strptime(
                            all_data['birth_date'], '%Y-%m-%d'
                        ).date()

                    # اضافه کردن داده‌های فرم فعلی
                    all_data.update(form.cleaned_data)

                    # گرفتن IP
                    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
                    if x_forwarded_for:
                        ip = x_forwarded_for.split(',')[0]
                    else:
                        ip = request.META.get('REMOTE_ADDR')

                    # ایجاد شیء مدل
                    application = FormSubmission(**all_data)
                    application.ip_address = ip

                    # مدیریت فایل آپلود شده
                    if 'resume' in request.FILES:
                        application.resume = request.FILES['resume']

                    application.save()

                    # پاک کردن session
                    del request.session['form_data']
                    request.session.modified = True

                    messages.success(request, 'Your information was successfully registered!!')
                    return redirect('success_page')

                except Exception as e:
                    messages.error(request, f'Error in data recording: {str(e)}')
            else:
                for field, error in errors.items():
                    form.add_error(field, error)
    else:
        session_data = request.session.get('form_data', {})

        if session_data.get('birth_date'):
            try:
                session_data['birth_date'] = datetime.strptime(
                    session_data['birth_date'], '%Y-%m-%d'
                ).date()
            except (ValueError, TypeError):
                session_data.pop('birth_date', None)

        if current_step == 'personal':
            form = PersonalInfoForm(initial=session_data)
        elif current_step == 'address':
            form = AddressInfoForm(initial=session_data)
        elif current_step == 'education':
            form = EducationCareerForm(initial=session_data)
        else:
            form = PersonalInfoForm(initial=session_data)

    # تعیین مراحل
    steps = ['personal', 'address', 'education']
    current_index = steps.index(current_step) if current_step in steps else 0
    next_step = steps[current_index + 1] if current_index < len(steps) - 1 else None
    prev_step = steps[current_index - 1] if current_index > 0 else None


    context = {
        'form': form,
        'current_step': current_step,
        'next_step': next_step,
        'prev_step': prev_step,
        'step_number': current_index + 1,
        'total_steps': len(steps),
        'PRIORITY_CHOICES': PRIORITY_CHOICES,
        'STATUS_CHOICES': STATUS_CHOICES,
        'GENDER_CHOICES': GENDER_CHOICES,
        'EDUCATION_CHOICES': EDUCATION_CHOICES,
        'PROVINCE_CHOICES': PROVINCE_CHOICES,
        'CITY_CHOICES': CITY_CHOICES,
        'current_year': timezone.now().year,
    }

    return render(request, 'form_create.html', context)


def success_page(request):
    return render(request, 'success.html')
