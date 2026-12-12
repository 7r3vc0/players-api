from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

from flasgger import Swagger

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": 'apispec_1',
            "route": '/apispec_1.json',
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/docs/"
}
swagger = Swagger(app, config=swagger_config)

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
    """
    Serve the index page.
    ---
    tags:
      - Home Hud
    responses:
      200:
        description: The index page.
        schema:
          type: string
    """
    return send_file('index.html')

@app.route('/players', methods=['GET'])
def get_players():
    """
    Get all players.
    ---
    tags:
      - Players
    responses:
      200:
        description: List of all players.
        schema:
          type: array
          items:
            type: object
            properties:
              name:
                type: string
              class:
                type: string
              level:
                type: integer
              affinity:
                type: string
              id:
                type: integer
    """
    return jsonify(players)

@app.route('/players/<int:player_id>', methods=['GET'])
def get_player(player_id):
    """
    Get a player by ID.
    ---
    tags:
      - Players
    parameters:
      - in: path
        name: player_id
        description: The ID of the player to retrieve.
        required: true
        type: integer
    responses:
      200:
        description: Player found.
        schema:
          type: object
          properties:
            name:
              type: string
            class:
              type: string
            level:
              type: integer
            affinity:
              type: string
            id:
              type: integer
      404:
        description: Player not found.
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    player = next((p for p in players if p["id"] == player_id), None)
    if player:
        return jsonify(player), 200
    return jsonify({'error': "Player not found", "message": "player not found"}), 404


@app.route('/players/filter', methods=['GET'])
def get_players_filtered():
    """
    Get players filtered by class.
    ---
    tags:
      - Players
    parameters:
      - in: query
        name: class
        description: The class to filter players by.
        required: false
        type: string
    responses:
      200:
        description: List of filtered players.
        schema:
          type: array
          items:
            type: object
            properties:
              name:
                type: string
              class:
                type: string
              level:
                type: integer
              affinity:
                type: string
              id:
                type: integer
    """
    class_filter = request.args.get("class")
    if class_filter:
        filtered_players = [p for p in players if p["class"] == class_filter]
    else:
        filtered_players = players
    return jsonify(filtered_players)

def validate_player_body():
    player = request.get_json()

    if not player:
        return None, (jsonify({
            'error': "Invalid input",
            "message": "request body is required"
        }), 400)

    if not player.get("name"):
        return None, (jsonify({
            'error': "Invalid input",
            "message": "name is required"
        }), 400)
    if not player.get("class"):
        return None, (jsonify({
            'error': "Invalid input",
            "message": "class is required"
        }), 400)
    if not isinstance(player.get("level"), int):
        return None, (jsonify({
            'error': "Invalid input",
            "message": "level must be an integer"
        }), 400)
    if not player.get("affinity"):
        return None, (jsonify({
            'error': "Invalid input",
            "message": "affinity is required"
        }), 400)

    return player, None

@app.route('/players', methods=['POST'])
def add_player():
    """
    Add a new player.
    ---
    tags:
      - Players
    parameters:
      - in: body
        name: player
        description: The player to add.
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
            class:
              type: string
            level:
              type: integer
            affinity:
              type: string
    responses:
      201:
        description: Player created successfully.
        schema:
          type: object
          properties:
            name:
              type: string
            class:
              type: string
            level:
              type: integer
            affinity:
              type: string
      404:
        description: Player not found.
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
      400:
        description: Invalid input.
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string    
    """
    player, error = validate_player_body()
    if error:
        return error

    new_player = {
        "id": len(players) + 1,
        "name": player["name"],
        "class": player["class"],
        "level": player["level"],
        "affinity": player["affinity"]
    }
    players.append(new_player)

    return jsonify(new_player), 201
    

@app.route('/players/<int:player_id>', methods=['PUT'])
def update_player(player_id):
    """
    Update an existing player by ID.

    ---
    tags:
      - Players
    parameters:
      - in: path
        name: player_id
        description: The ID of the player to update.
        required: true
        type: integer
      - in: body
        name: player
        description: The player data to update.
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
            class:
              type: string
            level:
              type: integer
            affinity:
              type: string
    responses:
      200:
        description: Player updated successfully.
        schema:
          type: object
          properties:
            id:
              type: integer
            name:
              type: string
            class:
              type: string
            level:
              type: integer
            affinity:
              type: string
      400:
        description: Invalid input.
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
      404:
        description: Player not found.
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    player, error = validate_player_body()
    if error:
        return error
          
    existing_player = next((p for p in players if p["id"] == player_id), None)
    if not existing_player:
        return jsonify({'error': "Player not found", "message": "player not found"}), 404

    existing_player["name"] = player["name"]
    existing_player["class"] = player["class"]
    existing_player["level"] = player["level"]
    existing_player["affinity"] = player["affinity"]
    return jsonify(existing_player), 200
    
@app.route('/players/<int:player_id>', methods=['DELETE'])
def delete_player(player_id):
    """
    Delete a player by ID.
    ---
    tags:
      - Players
    parameters:
      - in: path
        name: player_id
        description: The ID of the player to delete.
        required: true
        type: integer
    responses:
      204:
        description: Player deleted successfully.
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
      404:
        description: Player not found.
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    existing_player = next((p for p in players if p["id"] == player_id), None)
    if existing_player:
        players.remove(existing_player)
        return "", 204
    return jsonify({'error': "Player not found", "message": "player not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)