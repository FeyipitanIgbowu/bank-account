import re

from models.exceptions import InvalidEmail, WeakPassword


class User:
    def __init__(self, first_name, last_name, email, password):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password

    def validate_user_email(self, email):
        pattern = r"^[a-zA-Z0-9._%+-]+@gmail\.com$"
        if not re.findall(pattern, email):
            raise InvalidEmail("Your email is not valid")
        return "Successfully Validated Email"

    def validate_password(self, password):
        pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%#?&])[A-Za-z\d@$!%#?&]{8,}$"
        if not re.findall(pattern, password):
            raise WeakPassword("Your password must contain at least 8 characters")
        return "Successfully Validated Password"

