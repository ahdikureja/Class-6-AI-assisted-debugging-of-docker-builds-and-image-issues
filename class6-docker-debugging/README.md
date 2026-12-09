# Class 6 — AI-Assisted Docker Debugging


## Objective

Identify and fix build, runtime and network problems in a containerized Flask application. The corrected app should respond at `http://localhost:5000` with `Hello from Flask inside Docker!`.

`broken-flask/` preserves the intentional defects described on slides 41–42. The lecture gives the original Dockerfile but not the complete original Flask app, requirements or Compose file, so those starter files are reconstructed to reproduce the six described issues. `fixed-flask/` contains the corrected implementation based on slide 43. `Dockerfile.multistage` is an optional extension from slide 44.

## Debugging findings

| # | Expected symptom | Root cause | Correction |
|---|---|---|---|
| 1 | Pull access denied / image resolution failure | `pyhton:3.12-slim` is misspelled | Use `python:3.12-slim`. |
| 2 | COPY file not found | `requirment.txt` does not match `requirements.txt` | Correct the COPY filename. |
| 3 | `ModuleNotFoundError: No module named 'flask'` | Flask is absent from requirements | Add `Flask` to `requirements.txt`. |
| 4 | `PermissionError` creating or writing logs | `/app` is owned by root, but process runs as appuser | Create `logs` and change ownership before `USER appuser`. |
| 5 | Host cannot reach the running service | Flask binds only to the container's loopback interface | Bind Flask to `0.0.0.0`. |
| 6 | Host cannot reach service through wrong published port | App listens on 5000 but Compose targets 8000 | Map `5000:5000` and document the listening port with `EXPOSE 5000`. |

`EXPOSE` is metadata and does not publish a port on the host. The actual published mapping is set by `docker run -p` or Compose. `--no-cache-dir` reduces pip cache files, while copying requirements before application code improves Docker layer caching. `.dockerignore` keeps common local artifacts and environment files out of the build context. Running as `appuser` avoids running the application as root.

## Run the fixed application

Open a terminal from the repository root. Start Docker Desktop or another Docker Engine first.

```sh
cd fixed-flask
docker build --progress=plain -t flask-app:fixed .
docker run -d -p 5000:5000 --name class6-flask flask-app:fixed
docker ps
docker port class6-flask
curl http://localhost:5000
docker logs class6-flask
docker exec class6-flask id
docker exec class6-flask cat /app/logs/app.log
```

On Windows PowerShell, use `curl.exe http://localhost:5000` if `curl` resolves to a PowerShell alias. Visit the same URL in your browser. If port 5000 is already in use (including macOS AirPlay Receiver), free it safely or temporarily use `-p 5001:5000` and visit port 5001, then repeat the required port-5000 check when available.

Expected: build succeeds, container is `Up`, mapping is 5000 to 5000, greeting appears, logs have no traceback, `id` reports a non-root user, and the startup log is readable.

Stop and remove only this named practice container before using Compose:

```sh
docker stop class6-flask
docker rm class6-flask
docker compose config
docker compose up --build -d
docker compose ps
curl http://localhost:5000
docker compose logs web
docker compose down
```


The builder installs dependencies in a virtual environment. The runtime copies that environment from the named builder stage. Compare image sizes using actual output; no size reduction is claimed in advance.

## Reproduce the original failures

See [DEBUGGING.md](DEBUGGING.md) for the step-by-step procedure and AI prompt. Preserve `broken-flask/` by working in a copy. Record actual output and screenshots as you go.

## Verification status

The prepared source files were checked for Python syntax and Compose YAML structure. Docker is not available in the preparation environment, so Docker builds, runtime errors and HTTP responses have not been executed here. The symptoms above are expected results derived from the lecture and code, not captured terminal results. Complete the verification on your own Docker installation before reporting successful execution.

## Reference

IT Class 6, *AI-Assisted Debugging of Docker Builds and Image Issues*, slides 39–46. Plus W, 2026.
