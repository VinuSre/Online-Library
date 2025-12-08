from flask import Flask, request, jsonify
from Storage import load_media, save_media, next_id

app = Flask(__name__)
media = load_media()  # in-memory dict

@app.get("/media")
def list_media():
    category = request.args.get("category")
    items = [
        {"id": mid, **m}
        for mid, m in media.items()
        if category is None or m["category"] == category
    ]
    return jsonify(items)

@app.get("/media/search")
def search_media():
    name = request.args.get("name", "")
    for mid, m in media.items():
        if m["name"] == name:
            return jsonify({"id": mid, **m}), 200
    return jsonify({"error": "not found"}), 404

@app.get("/media/<mid>")
def get_media(mid):
    if mid not in media:
        return jsonify({"error": "not found"}), 404
    return jsonify({"id": mid, **media[mid]})

@app.post("/media")
def create_media():
    data = request.json or {}
    required = ["name", "author", "publication_date", "category"]
    if not all(k in data for k in required):
        return jsonify({"error": "missing fields"}), 400
    mid = next_id(media)
    media[mid] = {
        "name": data["name"],
        "author": data["author"],
        "publication_date": data["publication_date"],
        "category": data["category"],
    }
    save_media(media)
    return jsonify({"id": mid, **media[mid]}), 201

@app.delete("/media/<mid>")
def delete_media(mid):
    if mid not in media:
        return jsonify({"error": "not found"}), 404
    del media[mid]
    save_media(media)
    return jsonify({"status": "deleted"})

if __name__ == "__main__":
    app.run(debug=True)
