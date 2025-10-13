import taipy.gui.builder as tgb
from taipy.gui import Gui

from pages.food_facts import food_fact_page
from pages.unit_converter import converter_page
from pages.welcome import welcome_page

with tgb.Page() as root_page:
    tgb.text("# Taipy Food 🍜", mode="md")
    tgb.navbar()

taipy_food_pages = {
    "/": root_page,
    "welcome": welcome_page,
    "unit_converter": converter_page,
    "food_facts": food_fact_page,
}

taipy_food_gui = Gui(pages=taipy_food_pages)


if __name__ == "__main__":
    taipy_food_gui.run(use_reloader=True, port=5001, dark_mode=False)
