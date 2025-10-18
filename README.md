# Playing with reachy-2

# Dev

start stuff

```
source .venv/bin/activate
```


# Install stuff

```
pip install reachy2-sdk
```


# Run emulator

```bash
docker run --rm --platform linux/amd64 -p 8888:8888 -p 6080:6080 -p 50051:50051 --name reachy2 pollenrobotics/reachy2
```

Access:
- Simulation: http://localhost:6080/vnc.html?autoconnect=1&resize=remote
- Jupyter: http://localhost:8888/