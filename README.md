# test-server

A super simple fastapi app to test network routing.
Currently only offers a single API endpoint "ping" which aptly returns "pong".

Managed via uv, so simply run
```bash
uv run fastapi dev server.py --host='0.0.0.0'
```
