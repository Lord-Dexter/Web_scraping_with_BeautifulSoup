from bs4 import BeautifulSoup
import requests
import pandas as pd

url = 'https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue'

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

page = requests.get(url, headers= headers)

soup = BeautifulSoup(page.text, 'html.parser')

table = soup.find_all('table', class_ = 'wikitable sortable')[1]

world_titles = table.find_all('th')

world_table_titles = [title.text.strip() for title in world_titles]

column_data = table.find_all('tr')

df = pd.DataFrame(columns= world_table_titles)

for row in column_data[1:]:
    row_data = row.find_all('td')
    individual_row_data = [row.text.strip() for row in row_data]
    length = len(df)
    df.loc[length] = individual_row_data
print(df)