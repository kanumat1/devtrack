# DevTrack API

DevTrack is a small Django REST API for tracking engineering issues. It uses Python OOP classes and JSON files instead of Django database models.

## Run locally

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

The server runs at `http://127.0.0.1:8000/`.

## Data model

- `Reporter`: `id`, `name`, `email`, and `team`
- `Issue`: `id`, `title`, `description`, `status`, `priority`, `reporter_id`, and `created_at`
- A reporter can create many issues. Each issue stores the reporter's ID.
- Allowed statuses: `open`, `in_progress`, `resolved`, `closed`
- Allowed priorities: `low`, `medium`, `high`, `critical`

## Endpoints

Base URL: `http://127.0.0.1:8000/api`

| Method | URL                    | Description             |
| ------ | ---------------------- | ----------------------- |
| POST   | `/reporters/`          | Create a reporter       |
| GET    | `/reporters/`          | Get all reporters       |
| GET    | `/reporters/?id=1`     | Get one reporter        |
| POST   | `/issues/`             | Create an issue         |
| GET    | `/issues/`             | Get all issues          |
| GET    | `/issues/?id=1`        | Get one issue           |
| GET    | `/issues/?status=open` | Filter issues by status |

## Example Postman requests

The ready-to-run collection is available at `postman/DevTrack.postman_collection.json`. Import it into Postman, start the Django server, and run the collection in order. The collection stores the created reporter and issue IDs automatically and includes assertions for the expected HTTP status and response values.

### Create a reporter

`POST http://127.0.0.1:8000/api/reporters/`

Body → raw → JSON:

```json
{
  "name": "Alex Developer",
  "email": "alex@example.com",
  "team": "backend"
}
```

Expected status: `201 Created`.

### Create a critical issue

`POST http://127.0.0.1:8000/api/issues/`

Body → raw → JSON:

```json
{
  "title": "Login button not working on mobile",
  "description": "Users on iOS cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1
}
```

Expected status: `201 Created`. The response includes `created_at` and:

```json
"message": "[URGENT] Login button not working on mobile — needs immediate attention"
```

### Validation failure

Send the create-issue request with an empty title:

```json
{
  "title": "",
  "description": "Invalid issue",
  "status": "open",
  "priority": "high",
  "reporter_id": 1
}
```

Expected status: `400 Bad Request`.

### Not found

`GET http://127.0.0.1:8000/api/issues/?id=9999`

Expected status: `404 Not Found` with:

```json
{
  "error": "Issue not found"
}
```

## Verification checklist

Run these requests in Postman and save screenshots of at least one successful request and one failed request in the submission materials:

1. `GET /api/reporters/`
   ![alt text](image.png)
2. `POST /api/reporters/`
   ![alt text](image-1.png)
3. `GET /api/reporters/1`
   ![alt text](image-2.png)
4. `GET /api/issues/`
   ![alt text](image-3.png)
5. `POST /api/issues/` with `critical` priority
   ![alt text](image-4.png)
6. `GET /api/issues/1`
   ![alt text](image-5.png)
7. `GET /api/issues/?status=open`
   ![alt text](image-6.png)
8. `POST /api/issues/` with an empty title
   ![alt text](image-7.png)
9. `GET /api/issues/9999`
   ![alt text](image-8.png)

## Design decision

The project stores records in JSON files because the assignment explicitly requires `issues.json` and `reporters.json`.
The OOP classes remain separate in `issues/models.py`; views handle HTTP requests and file persistence.
Critical and low-priority issues use subclasses to demonstrate inheritance and method overriding.
