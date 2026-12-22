
class Burger:
    def __init__(self, ingredients, is_veggie=False):
        self.ingredients = ingredients
        self.is_veggie = is_veggie
        sum_calories = 0

    def __repr__(self):
        extra = ", is_veggie=True" if self.is_veggie else ""
        return f"Burger({self.ingredients}{extra})"

    @classmethod
    def cheeseburger(cls):
        return cls(['chicken', 'cheese', 'lettuce', 'tomato'])

    @classmethod
    def veggie(cls):
        return cls(["mushroom", "lettuce", "tomato", "avocado"])
        

    # Add the @staticmethod helper `._calories_for(ingredient)` below.
    @staticmethod
    def _calories_for(ingredient):
        ingredients_calories_table = {
            "beef": 250,
            "cheese": 110,
            "lettuce": 5,
            "tomato": 20,
            "mushroom": 15,
            "avocado": 80,
        }
        return ingredients_calories_table.get(ingredient, 0)


    def total_calories(self):
        """Return the sum of calories across all ingredients."""
        return sum(self._calories_for(item) for item in self.ingredients)