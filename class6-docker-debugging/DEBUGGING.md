# Debugging walkthrough

## Preparation

From the repository root, copy `broken-flask` to `work-flask` using your file manager (or `cp -R broken-flask work-flask` in Bash). Open a terminal in `work-flask`. Do not alter the preserved starter folder.

## AI-assisted investigation

Use the following prompt with the real output you collect. It follows the context, error, files, goal and constraints pattern on slide 11.

> I am debugging the Class 6 Flask project in Docker using a Python 3.12 slim image. My OS and Docker version are [insert actual values]. Here is my full error output: [paste actual output]. Here are my Dockerfile, requirements.txt, app.py and Compose configuration: [paste files]. Identify the failing stage, explain the root cause, recommend one minimal fix and give a verification command. Keep Python 3.12-slim and the non-root application user. The app must respond at http://localhost:5000. Do not delete unrelated containers or images.

ChatGPT's analysis of the lecture's starter files identifies the six issues listed in README.md. Apply and verify one change at a time as follows. BuildKit may report the first two problems in a different order; follow the actual output.

## 1. Base image and COPY path

```sh
docker version
docker build --progress=plain -t flask-app:debug .
```

Capture the failed build. Change `FROM pyhton:3.12-slim` to `FROM python:3.12-slim`. Rebuild with the same command and capture the missing file error if it appears. Correct `COPY requirment.txt .` to `COPY requirements.txt .`. Rebuild.

## 2. Missing dependency

Once the build succeeds, run:

```sh
docker run -d --name class6-debug -p 5000:5000 flask-app:debug
docker ps -a
docker logs class6-debug
```

Expected: the container exits due to missing Flask. Add `Flask` to `requirements.txt`. Remove the stopped debugging container (`docker rm class6-debug`), rebuild with the same build command, and rerun the same run/log commands.

## 3. Permission failure

Expected: the next runtime error concerns creating `/app/logs`. Replace `RUN useradd -m appuser` with:

```dockerfile
RUN useradd -m appuser \
    && mkdir -p logs \
    && chown -R appuser /app
```

Keep `USER appuser`. Remove the exited `class6-debug` container, rebuild and rerun. Check `docker ps`, `docker logs class6-debug`, and `docker exec class6-debug id`.

## 4. Loopback binding

With the running container and correct `-p 5000:5000` mapping, try `curl http://localhost:5000`. Expected: the host cannot reach Flask because it listens only on container loopback. In `app.py`, replace `host="127.0.0.1"` with `host="0.0.0.0"`.

```sh
docker stop class6-debug
docker rm class6-debug
docker build --progress=plain -t flask-app:debug .
docker run -d --name class6-debug -p 5000:5000 flask-app:debug
curl http://localhost:5000
docker logs class6-debug
```

## 5. Port and Compose configuration

Stop and remove the debug container first, to free host port 5000. Run `docker compose config` and then `docker compose up --build -d`. The wrong `5000:8000` mapping should prevent the host from reaching the app even though it is running. Inspect `docker compose ps`, `docker compose logs web`, and test the URL. Run `docker compose down`.

Change Compose to `"5000:5000"` and Dockerfile to `EXPOSE 5000`. Also update pip installation to `RUN pip install --no-cache-dir -r requirements.txt`. Rebuild and test as shown in README.md.

## Evidence to capture

- Failed image resolution and COPY errors from the build output.
- `docker logs` showing the missing Flask and permission errors.
- Final successful build, `docker ps` or `docker compose ps`, published port, browser or curl greeting, and clean runtime logs.
- Optional multi-stage build, non-root `id` output and actual image size comparison.

Do not submit the expected errors or example output as if they were observed. Replace this evidence checklist with your actual screenshots or logs if you decide to include them in your repository. Remove any personal or secret information from logs before publishing.
