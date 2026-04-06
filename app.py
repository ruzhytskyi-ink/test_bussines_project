# from flask import Flask
from flask import render_template
import connexion


app = connexion.App(__name__, specification_dir="./")
app.add_api("swagger.yml")

@app.route("/index")
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")




if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000, debug=True)