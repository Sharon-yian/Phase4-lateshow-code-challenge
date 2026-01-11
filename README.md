# Late Show API

A Flask REST API for managing late show episodes, guests, and appearances.

## Setup

1. Install dependencies:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Initialize database:
```bash
python seed.py
```

3. Run the application:
```bash
./run.sh
```

The API will be available at `http://localhost:5555`

## API Endpoints

### GET /episodes
Returns all episodes with basic info (id, date, number).

### GET /episodes/:id
Returns specific episode with full details including appearances.

### GET /guests
Returns all guests with basic info (id, name, occupation).

### POST /appearances
Creates a new appearance.

**Request body:**
```json
{
  "rating": 4,
  "episode_id": 1,
  "guest_id": 1
}
```

**Validation:**
- Rating must be integer between 1-5
- Episode and guest must exist

## Models

- **Episode**: id, date, number
- **Guest**: id, name, occupation  
- **Appearance**: id, rating, episode_id, guest_id