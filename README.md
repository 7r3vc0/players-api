# Players API

A simple RESTful API for managing RPG players, built with Flask.

This project was solely created by Trevor Garcia.

## Stack

- Python 3.x
- Flask

## Setup

1. Create and activate a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:

   ```bash
   python app.py
   ```

The server will start on `http://localhost:5000`.

## Endpoints

### `GET /`

Returns the `index.html` page.

### `GET /players`

Returns a JSON array of all players.

### `GET /players/<id>`

Returns a single player.

- `200 OK` – player found
- `404 Not Found` – response body:

  ```json
  {
    "error": "Player not found",
    "message": "player not found"
  }
  ```

### `GET /players/filter?class=<className>`

Returns all players, optionally filtered by their `class` field.

### `POST /players`

Creates a new player.

- Expects JSON like:

  ```json
  {
    "name": "New Player",
    "class": "Mage",
    "level": 5,
    "affinity": "Fire"
  }
  ```

- Rules:
  - `name` – required, string  
  - `class` – required, string  
  - `level` – required, integer  
  - `affinity` – required, string  

- Responses:
  - `201 Created` – returns the created player with server-assigned `id`
  - `400 Bad Request` – invalid input, JSON shape:

    ```json
    {
      "error": "Invalid input",
      "message": "name is required"
    }
    ```

### `PUT /players/<id>`

Replaces an existing player with new data.

- Expects the same JSON shape as `POST` (full player object, without `id`).

- Responses:
  - `200 OK` – returns the updated player
  - `400 Bad Request` – invalid body (same error JSON as above)
  - `404 Not Found` – player with this `id` does not exist

### `DELETE /players/<id>`

Deletes a player.

- `204 No Content` – successfully deleted, empty body
- `404 Not Found` – player not found (same error JSON as `GET`)

## Notes

- Data is stored in memory only. Restarting the server resets the players list.
- Player IDs are assigned by the server; clients should not send their own IDs.

## Error Responses

This API uses a consistent JSON error envelope for failures:

```json
{
  "error": "Invalid input",
  "message": "level must be an integer"
}

## API Documentation (Swagger)

This project uses Swagger UI for interactive API docs.

- Start the server:

  ```bash
  python app.py
  ```

- Open Swagger UI in your browser:

  - `http://localhost:5000/docs/`

From there you can try all **/players** CRUD endpoints directly in the browser using the **"Try it out"** button.