

import json
import requests  
import re

def get_movie_data(name: str) -> dict:
    url = "http://www.omdbapi.com/"
    
    params = {'t': name, 'r': 'json', 'apikey': 'dfa161b8'} # using my API key to get the data 
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        return response.json() #returns a dictionary for the words
    else:
        return {}

def rt_rating(movie_data: dict) -> int:   #getting the rateing 
    for rating in movie_data.get('Ratings', []):
        if rating['Source'] == 'Rotten Tomatoes':
            return int(rating['Value'].replace('%', ''))
    

def get_joke_data(word: str) -> dict:
    url = "https://icanhazdadjoke.com/search"
    params = {'term': word, 'limit': 2}
    # The live dad joke API requires this header to return JSON data
    headers = {'Accept': 'application/json'} 
    response = requests.get(url, params=params, headers=headers)
    
    if response.status_code == 200:
        return response.json()
    else:
        return {}

def get_jokes(plot: str) -> tuple:
    words = [w.strip(",.!;:") for w in plot.split()]
    sorted_words = sorted(words, key=len, reverse=True)
    
    for word in sorted_words:
        joke_data = get_joke_data(word)
        if joke_data.get('results') and len(joke_data['results']) > 0:
            joke_list = [j['joke'] for j in joke_data['results']]
            return (word, joke_list)
    return (None, None)

def highlight(word: str, sentence: str) -> str: #specific request from coursera to format the word 
    
    return re.sub(re.escape(word), f"**{word}**", sentence, flags=re.IGNORECASE)

def haha_me(movie_title: str) -> str:
    movie_dict = get_movie_data(movie_title)
    if not movie_dict or movie_dict.get('Response') == 'False':
        return f"No movie found: {movie_title}"
    
    rating_val = rt_rating(movie_dict)
    plot = movie_dict.get('Plot', '')
    keyword, jokes = get_jokes(plot)
    
    if keyword is None:
        return "I've got no jokes about this movie. It's too serious!"

    
    if rating_val == -1:
        commentary, rt_display = "Hope you like them!", "N/A"
    elif rating_val < 70:
        commentary, rt_display = "Hope they're better than the movie!", f"{rating_val}%"
    else:
        commentary, rt_display = "Hope they're as good as the movie!", f"{rating_val}%"

    highlighted_plot = highlight(keyword, plot)
    highlighted_jokes = [highlight(keyword, j) for j in jokes]
    
    
    res = movie_dict['Title'] + "\n"
    res += f"Rotten Tomatoes rating: {rt_display}\n"
    res += highlighted_plot + "\n"
    res += f"Speaking of **{keyword}**, that reminds me of some jokes.\n"
    res += commentary + "\n\n"
    res += "\n".join(highlighted_jokes)
    
    return res


print(haha_me('Sherlock Holmes'))















