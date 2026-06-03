import pytest
from recipes import Ingredient, Recipe, DietaryRecipe, ShoppingList


def test_1():
    a = Ingredient("Мука", 500, "г")

    assert a.name == "Мука"
    assert a.quantity == 500.0
    assert a.unit == "г"


def test_2():
    with pytest.raises(ValueError):
        Ingredient("Мука", 0, "г")


def test_3():
    a = Ingredient("Мука", 500, "г")

    assert str(a) == "Мука: 500.0 г"


def test_4():
    a = Ingredient("Мука", 500, "г")
    b = Ingredient("Мука", 1000, "г")
    c = Ingredient("Сахар", 500, "г")

    assert a == b
    assert a != c


def test_5():
    a = Recipe("Блины")

    a.add_ingredient(Ingredient("Мука", 500, "г"))
    a.add_ingredient(Ingredient("Мука", 300, "г"))

    assert len(a) == 1
    assert a.ingredients[0].quantity == 800.0


def test_6():
    a = Recipe("Блины")
    a.add_ingredient(Ingredient("Мука", 500, "г"))

    b = a.scale(2)

    assert b.ingredients[0].quantity == 1000.0
    assert a.ingredients[0].quantity == 500.0


def test_7():
    a = Recipe("Блины")

    with pytest.raises(ValueError):
        a.scale(0)


def test_8():
    a = DietaryRecipe("Салат", "веган")
    a.add_ingredient(Ingredient("Огурец", 2, "шт"))

    b = a.scale(3)

    assert type(b) == DietaryRecipe
    assert b.diet_type == "веган"
    assert b.ingredients[0].quantity == 6.0


def test_9():
    a = Recipe("Блины")
    a.add_ingredient(Ingredient("Мука", 500, "г"))

    b = ShoppingList()
    b.add_recipe(a, 2)

    c = b.get_list()

    assert len(c) == 1
    assert c[0].name == "Мука"
    assert c[0].quantity == 1000.0


def test_10():
    a = Recipe("Блины")
    a.add_ingredient(Ingredient("Мука", 500, "г"))

    b = Recipe("Омлет")
    b.add_ingredient(Ingredient("Яйцо", 3, "шт"))

    c = ShoppingList()
    c.add_recipe(a, 1)
    c.add_recipe(b, 1)

    c.remove_recipe("Блины")

    d = c.get_list()

    assert len(d) == 1
    assert d[0].name == "Яйцо"


def test_11():
    a = Recipe("Блины")
    a.add_ingredient(Ingredient("Мука", 500, "г"))

    b = Recipe("Пирог")
    b.add_ingredient(Ingredient("Мука", 300, "г"))

    c = ShoppingList()
    c.add_recipe(a, 1)
    c.add_recipe(b, 1)

    d = c.get_list()

    assert len(d) == 1
    assert d[0].quantity == 800.0


def test_12():
    a = Recipe("Блины")
    a.add_ingredient(Ingredient("Мука", 500, "г"))

    b = Recipe("Омлет")
    b.add_ingredient(Ingredient("Яйцо", 3, "шт"))

    c = ShoppingList()
    c.add_recipe(a, 1)

    d = ShoppingList()
    d.add_recipe(b, 1)

    e = c + d

    assert len(e.get_list()) == 2
    assert len(c.get_list()) == 1
    assert len(d.get_list()) == 1
