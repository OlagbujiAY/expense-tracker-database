
from app.models.category import Category


def test_category_creation():
    category1 = Category("Food", "Expenses related to meals")

    assert category1.name == "Food"
    assert category1.description == "Expenses related to meals"


def test_category_string_representation():
    category1 = Category("Food", "Expenses related to meals")

    assert str(category1) == "Food"


def test_category_default_description():
    category1 = Category("Transport")

    assert category1.description == ""
