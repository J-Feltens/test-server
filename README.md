# test-server

A super simple fastapi app to test network routing.

## API Endpoints
- `/ping`
    - aptly returns "pong"
- `/info`
    - returns basic system information, including host ip and platform

## Usage
Managed via uv, so simply run
```bash
uv run fastapi dev server.py --host='0.0.0.0'
```
