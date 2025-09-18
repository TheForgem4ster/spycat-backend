import requests
from difflib import get_close_matches
from typing import List, Union



#   Exceptions
class ValidationError(Exception):
    """Base class for all validation errors."""
    pass


class BreedApiUnavailable(ValidationError):
    """Raised when TheCatAPI is unreachable or returns invalid data."""
    def __init__(self, message: str = "Cat API is not available right now."):
        self.message = message
        super().__init__(self.message)


class BreedNotFound(ValidationError):
    """Raised when a breed is not found in TheCatAPI list."""
    def __init__(self, breed_name: str, suggestions: List[str] = None):
        self.breed_name = breed_name
        self.suggestions = suggestions or []
        message = f"Breed '{breed_name}' not found."
        super().__init__(message)


class InvalidField(ValidationError):
    """Raised when a specific field has invalid value."""
    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")



#   Validators
def validate_name(name: str) -> None:
    """Validate cat name."""
    if not name or not name.strip():
        raise InvalidField("name", "Name cannot be empty")
    if len(name) > 25:
        raise InvalidField("name", "Name is too long (max 25 characters)")
    if not name.replace(" ", "").isalpha():
        raise InvalidField("name", "Name must contain only letters and spaces")


def validate_years_experience(years_experience: int) -> None:
    """Validate years of experience."""
    if not isinstance(years_experience, int):
        raise InvalidField("years_experience", "Years of experience must be an integer")
    if years_experience < 0:
        raise InvalidField("years_experience", "Years of experience cannot be negative")
    if years_experience > 60:
        raise InvalidField("years_experience", "Years of experience is unrealistically high")


def validate_salary(salary: Union[int, float]) -> None:
    """Validate salary value."""
    if not isinstance(salary, (int, float)):
        raise InvalidField("salary", "Salary must be a number")
    if salary <= 0:
        raise InvalidField("salary", "Salary must be greater than zero")
    if salary > 10000:
        raise InvalidField("salary", "Salary is too high for a cat")


def validate_cat_id(cat_id: int) -> None:
    """Validate cat ID before DB operations."""
    if not isinstance(cat_id, int):
        raise InvalidField("cat_id", "Cat ID must be an integer")
    if cat_id <= 0:
        raise InvalidField("cat_id", "Cat ID must be a positive integer")


def validate_breed(breed_name: str) -> None:
    """Validate breed against TheCatAPI."""
    url = "https://api.thecatapi.com/v1/breeds"
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
    except requests.RequestException:
        raise BreedApiUnavailable("Cat API is not reachable right now.")

    breeds = resp.json()
    if not breeds:
        raise BreedApiUnavailable("Cat API returned empty breed list.")

    breed_names = [b["name"].lower() for b in breeds]

    if breed_name.lower() not in breed_names:
        suggestions = get_close_matches(breed_name.lower(), breed_names, n=3, cutoff=0.6)
        raise BreedNotFound(breed_name, suggestions)


def validate_cat_data(name: str, years_experience: int, breed: str, salary: Union[int, float]) -> None:
    """
    Composite validator for creating a Cat.
    Calls all field-specific validators.
    """
    validate_name(name)
    validate_years_experience(years_experience)
    validate_salary(salary)
    validate_breed(breed)
