# pi-calculator-app
Building an asynchronous task queue with Celery and Docker is a perfect way to practice modern Python architecture.
## API Documentation

### 1️`/calculate_pi?n=<digits>`
Starts async calculation of Pi.

**Example:**
`GET /calculate_pi?n=100`

**Response:**
```json
{"task_id": "uuid"}
