import requests
from bs4 import BeautifulSoup


URL = 'https://www.example.com' 

try:
    
    response = requests.get(URL)
    response.raise_for_status() 
    soup = BeautifulSoup(response.text, 'html.parser')

   
    article_titles = soup.find_all('h2', class_='article-title')

    print(f"--- Article Titles from {URL} ---")
    if article_titles:
        for title in article_titles:
            print(title.text.strip())
    else:
        print("No article titles found. Please check the website's HTML structure.")

except requests.exceptions.RequestException as e:
    print(f"Error: An error occurred while fetching the URL. {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
