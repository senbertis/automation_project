import re

from data.data import Person
from faker import Faker

faker_en = Faker(locale="en")

def clean_address(address: str) -> str:
    return re.sub(r'\s+', ' ', address).strip()

def generator_person():
    yield Person(
        full_name=faker_en.first_name() + " " + faker_en.last_name(),
        email=faker_en.email(),
        current_address=clean_address(faker_en.address()),
        permanent_address=clean_address(faker_en.address()),
    )
