import re
from datetime import datetime, date
from django.utils import timezone

def validate(data, rules):
    errors = {}

    for field, field_rules in rules.items():
        value = data.get(field)

        if field in ['agree_to_terms', 'is_active', 'newsletter_subscription']:
            value = data.get(field) == 'on' or data.get(field) == 'true'

        for rule in field_rules:
            if ":" in rule:
                rule_name, param = rule.split(":", 1)
            else:
                rule_name, param = rule, None

            # Required validation
            if rule_name == "required":
                if value is None or (isinstance(value, str) and str(value).strip() == ""):
                    errors[field] = f"Field {field.replace('_', ' ')} is required."

            # Minimum length validation
            elif rule_name == "min" and value and isinstance(value, str) and str(value).strip() != "":
                if len(str(value).strip()) < int(param):
                    errors[field] = f"Field {field.replace('_', ' ')} at least {param} characters long."

            # Maximum length validation
            elif rule_name == "max" and value and isinstance(value, str) and str(value).strip() != "":
                if len(str(value).strip()) > int(param):
                    errors[field] = f"Field {field.replace('_', ' ')} must be {param} characters long."

            # In list validation
            elif rule_name == 'in' and value and str(value).strip() != "":
                allowed_values = param.split(",")
                if value not in allowed_values:
                    errors[field] = f"Field {field.replace('_', ' ')} must be {', '.join(allowed_values)}."

            # Future date validation
            elif rule_name == 'future_date' and value and str(value).strip() != "":
                try:
                    if isinstance(value, str):
                        input_date = datetime.strptime(value, '%Y-%m-%d').date()
                    else:
                        input_date = value

                    today = timezone.now().date()
                    if input_date <= today:
                        errors[field] = f"Date {field.replace('_', ' ')} must be in the future."
                except ValueError:
                    errors[field] = f"Field {field.replace('_', ' ')} must be a valid date."

            elif rule_name == 'past_date' and value and str(value).strip() != "":
                try:
                    if isinstance(value, str):
                        input_date = datetime.strptime(value, '%Y-%m-%d').date()
                    else:
                        input_date = value

                    today = timezone.now().date()
                    if input_date >= today:
                        errors[field] = f"Date {field.replace('_', ' ')} must be in the past."
                except ValueError:
                    errors[field] = f"Field {field.replace('_', ' ')} must be a valid date."

            # Email validation
            elif rule_name == 'email' and value and str(value).strip() != "":
                email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
                if not re.match(email_pattern, value):
                    errors[field] = "Please enter a valid email address."

            # Phone validation (for Iranian mobile numbers)
            elif rule_name == 'phone' and value and str(value).strip() != "":
                phone_pattern = r'^09\d{9}$'
                if not re.match(phone_pattern, str(value)):
                    errors[field] = "Please enter a valid mobile number (09123456789)."

            # URL validation
            elif rule_name == 'url' and value and str(value).strip() != "":
                url_pattern = r'^(https?://)?([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(/\S*)?$'
                if not re.match(url_pattern, value):
                    errors[field] = "Please enter a valid URL."

            # Hex color validation
            elif rule_name == 'hex_color' and value and str(value).strip() != "":
                hex_color_pattern = r'^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$'
                if not re.match(hex_color_pattern, value):
                    errors[field] = "Please enter a valid HEX color."

            # Digit validation
            elif rule_name == 'digit' and value and str(value).strip() != "":
                if not str(value).isdigit():
                    errors[field] = f"Field {field.replace('_', ' ')} must be a number."

            # Integer validation with range
            elif rule_name == 'between' and value and str(value).strip() != "":
                try:
                    num = int(value)
                    min_val, max_val = map(int, param.split(','))
                    if num < min_val or num > max_val:
                        errors[field] = f"Field {field.replace('_', ' ')} must be between {min_val} and {max_val}."
                except ValueError:
                    errors[field] = f"Field {field.replace('_', ' ')} must be an integer."

            # Boolean validation
            elif rule_name == 'boolean' and value:
                if str(value).lower() not in ['true', 'false', '1', '0', 'on', 'off']:
                    errors[field] = f"Field {field.replace('_', ' ')} must be a valid boolean."

            # Required if validation
            elif rule_name == 'required_if' and param:
                target_field, target_value = param.split(',', 1)
                target_field_value = data.get(target_field)
                if target_field_value == target_value and (value is None or str(value).strip() == ""):
                    errors[field] = f"Field {field.replace('_', ' ')} require {target_field.replace('_', ' ')} {target_value}"

            # National code validation
            elif rule_name == 'national_code' and value and str(value).strip() != "":
                if not value.isdigit():
                    errors[field] = 'National code must be 10 digits.'
                elif len(value) != 10:
                    errors[field] = 'National code must be 10 digits.'
                else:
                    check = int(value[9])
                    s = sum(int(value[x]) * (10 - x) for x in range(9)) % 11
                    if not ((s < 2 and check == s) or (s >= 2 and check + s == 11)):
                        errors[field] = 'National code is not valid'
    return errors