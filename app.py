from flask import Flask, render_template, request
import requests

app = Flask(__name__, template_folder="templates")

@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    
    if request.method == "POST":
        username = request.form.get("username")
        
        url = f"https://leetcode-stats-api.herokuapp.com/{username}"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
    
    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
