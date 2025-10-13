import pandas as pd
import taipy.gui.builder as tgb

url_image = "./images/food.avif"

with open("description.md", "r") as description:
    description_text = description.read()

open_pane = False


def upload_restaurants(state):
    state.favorite_restaurants = pd.read_csv(state.favorite_restaurants_url)


## Upload file with restarants
favorite_restaurants_url = None
favorite_restaurants = pd.DataFrame()

with tgb.Page() as welcome_page:
    with tgb.pane(open=open_pane):
        tgb.text("## Contact information", mode="md")
        tgb.text("taipy_food@taipy_food.com")

    tgb.text("# Taipy Food 🍱", mode="md")

    with tgb.layout("1 3"):
        with tgb.part():
            tgb.text("## Why Choose Taipy Food?", mode="md")
            tgb.text(
                "It's the ultimate tool for making cookingeasier and more fun!",
                mode="md",
            )
            tgb.image(
                url_image,
                width="200px",
            )

        with tgb.part():
            tgb.text(description_text, mode="md")

            with tgb.expandable("External Resources", expanded=False):
                tgb.text(
                    "* [Food and Agriculture organization (FAO)](https://www.fao.org/)",
                    mode="md",
                )
                tgb.text(
                    "* [United States Department of Agriculture (USDA)](https://www.usda.gov/)",
                    mode="md",
                )

            with tgb.expandable("Favorite Restaurants", expanded=False):
                tgb.file_selector(
                    content="{favorite_restaurants_url}",
                    label="Upload restaurants",
                    on_action=upload_restaurants,
                    extensions=".csv",
                    drop_message="Yum Yum!",
                )
                tgb.table("{favorite_restaurants}", height="60vh", rebuild=True)
