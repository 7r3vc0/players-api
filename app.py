from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

players = [
    {"name": "Player 1",
     "class": "Warrior",
     "level": 1,
     "affinity": "Fire",
     "id": 1},
     {"name": "Player 2",
      "class": "Mage",
      "level": 1,
      "affinity": "Water",
      "id": 2},
     {"name": "Player 3",
      "class": "Rogue",
      "level": 1,
      "affinity": "Earth",
      "id": 3}
]

@app.route('/') 
def index():
    return send_file('index.html')

@app.route('/players', methods=['GET'])
def get_players():
    return jsonify(players)

@app.route('/players/<int:player_id>', methods=['GET'])
def get_player(player_id):
    player = next((p for p in players if p["id"] == player_id), None)
    if player:
        return jsonify(player), 200
    return jsonify({'error': "Player not found", "message": "player not found"}), 404


@app.route('/players/filter', methods=['GET'])
def get_players_filtered():
    class_filter = request.args.get("class")
    if class_filter:
        filtered_players = [p for p in players if p["class"] == class_filter]
    else:
        filtered_players = players
    return jsonify(filtered_players)

@app.route('/players', methods=['POST'])
def add_player():
    player = request.get_json()

    if not player.get("name"):
        return jsonify({
            'error': "Invalid input",
            "message": "name is required"
            }), 400
    
    if not player.get("class"):
        return jsonify({
            'error': "Invalid input",
            "message": "class is required"
            }), 400
    
    if not isinstance(player.get("level"), int):
        return jsonify({
            'error': "Invalid input",
            "message": "level must be an integer"
            }), 400
    
    if not player.get("affinity"):
        return jsonify({
            'error': "Invalid input",
            "message": "affinity is required"
            }), 400
    
    new_player= {
        "name": player["name"],
        "class": player["class"],
        "level": player["level"],
        "affinity": player["affinity"],
        "id": max([p["id"] for p in players]) + 1 if players else 1
    }
    players.append(new_player)
    return jsonify(new_player), 201

@app.route('/players/<int:player_id>', methods=['PUT'])
def update_player(player_id):
    player = request.get_json()

    if not player:
        return jsonify({
            'error': "Invalid input",
            "message": "player data is required"
            }), 400
    
    if not player.get("name"):
        return jsonify({
            'error': "Invalid input",
            "message": "name is required"
            }), 400
    
    if not player.get("class"):
        return jsonify({
            'error': "Invalid input",
            "message": "class is required"
            }), 400
    
    if not isinstance(player.get("level"), int):
        return jsonify({
            'error': "Invalid input",
            "message": "level must be an integer"
            }), 400
    
    if not player.get("affinity"):
        return jsonify({
            'error': "Invalid input",
            "message": "affinity is required"
            }), 400

    existing_player = next((p for p in players if p["id"] == player_id), None)
    if existing_player:
        existing_player["name"] = player["name"]
        existing_player["class"] = player["class"]
        existing_player["level"] = player["level"]
        existing_player["affinity"] = player["affinity"]
        return jsonify(existing_player), 200
    return jsonify({'error': "Player not found", "message": "player not found"}), 404
  
    
@app.route('/players/<int:player_id>', methods=['DELETE'])
def delete_player(player_id):
    existing_player = next((p for p in players if p["id"] == player_id), None)
    if existing_player:
        players.remove(existing_player)
        return "", 204
    return jsonify({'error': "Player not found", "message": "player not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)