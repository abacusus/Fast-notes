import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options


TOPICS = [

"computer vision",
"natural language processing",
"reinforcement learning"

]

OUTPUT_NOTEBOOK = "Result.ipynb"


def create_driver():
    options = Options()
    # options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    return webdriver.Chrome(options=options)


def scrape_topic(driver, topic):
    driver.get("https://www.google.com")
    time.sleep(2)

    search_box = driver.find_element(By.NAME, "q")
    search_box.clear()
    search_box.send_keys(topic)
    search_box.send_keys(Keys.RETURN)



    time.sleep(11)  # time for results to load

    extracted = []

    for cls in ["pWvJNd"]:
        elements = driver.find_elements(By.CLASS_NAME, cls)

        for el in elements:
            html = el.get_attribute("innerHTML").strip()

            if html and html not in extracted:
                    extracted.append(html)

        return extracted


def save_to_ipynb(results, filename):
    cells = []

    for topic, contents in results.items():

        if contents:
            joined_html = "<br><br>".join(contents)
        else:
            joined_html = "<p>No content found.</p>"

        # HTML-rendered markdown cell
        cell = {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                f"# {topic}\n\n",
                joined_html
            ]
        }

        cells.append(cell)

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 5
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(notebook, f, ensure_ascii=False, indent=2)


def main():
    driver = create_driver()
    all_results = {}

    try:
        for topic in TOPICS:
            print(f"Searching: {topic}")
            data = scrape_topic(driver, topic)
            all_results[topic] = data
            print(f"Found {len(data)} entries\n")

    finally:
        driver.quit()

    save_to_ipynb(all_results, OUTPUT_NOTEBOOK)
    print(f"Saved all topics to {OUTPUT_NOTEBOOK}")


if __name__ == "__main__":
    main()