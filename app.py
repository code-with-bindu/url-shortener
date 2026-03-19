from flask import Flask, redirect, request
import redis
import string
import random

app = Flask(__name__)
r = redis.Redis(host='redis', port=6379, decode_responses=True)

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@app.route('/')
def home():
    return '''
    <h1>🔗 URL Shortener</h1>
    <form method="POST" action="/shorten">
        <input name="url" placeholder="Enter long URL" size="50">
        <button type="submit">Shorten!</button>
    </form>
    '''

@app.route('/shorten', methods=['POST'])
def shorten():
    long_url = request.form['url']
    code = generate_code()
    r.set(f"url:{code}", long_url)
    r.set(f"clicks:{code}", 0)
    return f'''
    <h1>✅ URL Shortened!</h1>
    <p>Short URL: <a href="/{code}">http://localhost:5000/{code}</a></p>
    <p><a href="/">Shorten another</a></p>
    '''

@app.route('/<code>')
def redirect_url(code):
    long_url = r.get(f"url:{code}")
    if long_url:
        r.incr(f"clicks:{code}")
        return redirect(long_url)
    return "URL not found!", 404

@app.route('/stats/<code>')
def stats(code):
    long_url = r.get(f"url:{code}")
    clicks = r.get(f"clicks:{code}")
    return f'''
    <h1>📊 URL Stats</h1>
    <p>Short Code: {code}</p>
    <p>Long URL: {long_url}</p>
    <p>Total Clicks: {clicks}</p>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)