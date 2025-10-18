import unittest
from models.exceptions import InvalidEmail, WeakPasswordException
from models.user import User

class TestUser(unittest.TestCase):

    def test_that_you_cannot_validate_wrong_email(self):
        self.user = User("John", "Doe", "feyiigbowu@gmail.com", "123@ABcc_")
        with self.assertRaises(InvalidEmail):
            self.user.validate_user_email("Feyiigbowu")

    def test_that_you_can_validate_correct_username(self):
        self.user = User("John", "Doe", "feyiigbowu@gmail.com", "123@ABcc_")
        response = self.user.validate_user_email("Feyiigbowu@gmail.com")
        self.assertEqual(response, "Successfully Validated Email")

    def test_that_you_can_validate_correct_password(self):
        self.user = User("John", "Doe", "feyiigbowu@gmail.com", "123@ABcc$")
        response = self.user.validate_password("123@ABcc$")
        self.assertEqual(response, "Successfully Validated Password")

    def test_that_you_cannot_validate_wrong_password(self):
        self.user = User("John", "Doe", "feyiigbowu@gmail.com","123@ABcc$" )
        with self.assertRaises(WeakPasswordException):
            self.user.validate_password("1223")
