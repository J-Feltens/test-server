import socket
import platform
from fastapi import FastAPI

app = FastAPI()

@app.get("/ping")
async def ping():
    return {"pong"}

@app.get("/info")
async def info():
    # get host ip address
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    host_address = s.getsockname()[0])
    s.close()

    machine_info = {
            'host': host_address,
            'architecture': architecture(),
            'machine': machine(),
            'node': node(),
            'platform': platform(),
            'processor': processor(),	
            'python_build': python_build(),
            'python_version': python_version(),
            'release': release(),
            'system': system(),
            'version': version(),
    }
    return machine_info
