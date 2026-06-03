from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)

room_changes = {}

@app.route("/")
def home():
    try:
        with open("roomchanges.json", "r") as file:
            room_changes = json.load(file)
    except:
        room_changes = {}

    return render_template("index.html", room_changes=room_changes)
@app.route("/add", methods=["POST"])
def add():

    if len(room_changes) >= 6:
        oldest_key = list(room_changes.keys())[0]
        del room_changes[oldest_key]

    class_name = request.form["class"]
    before = request.form["before"]
    now = request.form["now"]
    time = request.form["time"]

    room_changes[class_name] = {
        "before": before,
        "now": now,
        "time": time
    }

    with open("roomchanges.json", "w") as file:
        json.dump(room_changes, file, indent=4)

    return redirect("/")

@app.route("/delete", methods=["POST"])
def delete():
    class_name = request.form["class"]

    if class_name in room_changes:
        del room_changes[class_name]

    return redirect("/")

app.run(host="0.0.0.0", port=5000)
with open("roomchanges.json", "w") as file:
    json.dump(room_changes, file, indent=4)

