from flask import Flask,render_template
import requests
import os
from dotenv import load_dotenv
app=Flask(__name__)

API_KEY=os.getenv("NEWSAPI_KEY")
BASE_URL=os.getenv("NEWS_BASE_URL","https://newsapi.org/v2/top-headlines")

if not API_KEY:
    raise RuntimeError("NEWSAPI_KEY is not set. Add it to .env locally or set it in render")

@app.route("/")
@app.route("/<category>")
def home(category='business'):
    url=f"{BASE_URL}?country=us&category={category}&apiKey={API_KEY}"
    r=requests.get(url).json()

    news={
        'articles': r.get("articles",[])
    }
    categories=["business","entertainment","general","health","science","sports","technology"]

    return render_template("home.html", allNews=news, activeCategory=category,categories=categories)

if __name__=='__main__':
    app.run(debug=True)