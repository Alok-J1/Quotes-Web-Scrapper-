from bs4 import BeautifulSoup as bs 
import pandas as pd
import requests
from datetime import datetime 

url = "https://quotes.toscrape.com/"
rewsponse = requests.get(url)
soup = bs(rewsponse.text, 'html.parser') 

quotes = [] 
authors = []
tags = []

quote_div = soup.find_all('div', class_='quote')

for quote in quote_div:
    text = quote.find('span', class_='text').text
    quotes.append(text)
    
    author = quote.find('small', class_='author').text
    authors.append(author)
    
    tag_list = [tag.text for tag in quote.find_all('a', class_='tag')]
    tags.append(', '.join(tag_list))

df = pd.DataFrame({
    'Quote': quotes,
    'Author': authors,
    'Tags': tags,
    'Scraped_Date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')  # Now datetime is available
})

print(df.head())

df.to_excel('quotes_data.xlsx', index=False, sheet_name='Quotes')
print("Data saved to quotes_data.xlsx")

timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')  # datetime is now properly imported
df.to_csv(f'quotes_{timestamp}.csv', index=False,encoding='utf-8-sig')
print(f"Data saved to quotes_{timestamp}.csv")

print(f"\nSaved {len(df)} records")
print(f"Columns: {list(df.columns)}")