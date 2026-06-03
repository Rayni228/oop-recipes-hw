class Ingredient:
    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, x):
        x = float(x)
        if x <= 0:
            raise ValueError("Количество должно быть положительным")
        self._quantity = x

    def __str__(self):
        return self.name + ": " + str(self.quantity) + " " + self.unit

    def __repr__(self):
        return "Ingredient(" + repr(self.name) + ", " + repr(self.quantity) + ", " + repr(self.unit) + ")"

    def __eq__(self, other):
        if type(other) != Ingredient:
            return False

        if self.name == other.name:
            if self.unit == other.unit:
                return True

        return False


class Recipe:
    def __init__(self, title, ingredients=None):
        self.title = title

        if ingredients == None:
            self.ingredients = []
        else:
            self.ingredients = ingredients

    def add_ingredient(self, ingredient):
        for i in self.ingredients:
            if i == ingredient:
                i.quantity = i.quantity + ingredient.quantity
                return

        self.ingredients.append(ingredient)

    @staticmethod
    def is_valid_ratio(ratio):
        if type(ratio) == int:
            if ratio > 0:
                return True

        if type(ratio) == float:
            if ratio > 0:
                return True

        return False

    def scale(self, ratio):
        if Recipe.is_valid_ratio(ratio) == False:
            raise ValueError("Коэффициент должен быть положительным числом")

        a = []

        for i in self.ingredients:
            b = Ingredient(i.name, i.quantity * ratio, i.unit)
            a.append(b)

        c = Recipe(self.title, a)
        return c

    def __len__(self):
        return len(self.ingredients)

    def __str__(self):
        s = "Рецепт: " + self.title + "\n"

        for i in self.ingredients:
            s = s + str(i) + "\n"

        return s


class DietaryRecipe(Recipe):
    def __init__(self, title, diet_type, ingredients=None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio):
        if Recipe.is_valid_ratio(ratio) == False:
            raise ValueError("Коэффициент должен быть положительным числом")

        a = []

        for i in self.ingredients:
            b = Ingredient(i.name, i.quantity * ratio, i.unit)
            a.append(b)

        c = DietaryRecipe(self.title, self.diet_type, a)
        return c

    def __str__(self):
        s = "[" + self.diet_type + "] " + self.title + "\n"

        for i in self.ingredients:
            s = s + str(i) + "\n"

        return s


class ShoppingList:
    def __init__(self):
        self._items = []

    def add_recipe(self, recipe, portions):
        if portions <= 0:
            raise ValueError("Количество порций должно быть положительным")

        a = recipe.scale(portions)

        for i in a.ingredients:
            self._items.append([i, recipe.title])

    def remove_recipe(self, title):
        a = []

        for i in self._items:
            if i[1] != title:
                a.append(i)

        self._items = a

    def get_list(self):
        a = []

        for i in self._items:
            b = i[0]
            flag = False

            for j in a:
                if j == b:
                    j.quantity = j.quantity + b.quantity
                    flag = True

            if flag == False:
                c = Ingredient(b.name, b.quantity, b.unit)
                a.append(c)

        for i in range(len(a)):
            for j in range(len(a) - 1):
                if a[j].name > a[j + 1].name:
                    x = a[j]
                    a[j] = a[j + 1]
                    a[j + 1] = x

        return a

    def __add__(self, other):
        a = ShoppingList()

        for i in self._items:
            a._items.append(i)

        for i in other._items:
            a._items.append(i)

        return a
