# Class-6-AI-assisted-debugging-of-docker-builds-and-image-issues

# Class 6 – AI-Assisted Debugging of Docker Builds and Image Issues

## Project Overview

The objective was to diagnose, troubleshoot, and resolve build-time and runtime errors in a deliberately misconfigured Flask application using Docker and AI-assisted debugging techniques.

The application was successfully repaired, containerized, and tested using GitHub Codespaces and Docker Compose.

## Technologies Used

- Python 3.12
- Flask
- Docker
- Docker Compose
- GitHub Codespaces
- GitHub
- ChatGPT
- Linux Terminal

## Learning Objectives

- Analyze Docker build errors and container logs.
- Identify incorrect Dockerfile instructions.
- Resolve missing files and dependency installation issues.
- Troubleshoot container startup and file permissions.
- Understand network binding and port mapping.
- Configure and validate Docker Compose.
- Improve Docker image efficiency and container security.
- Use AI responsibly to diagnose and verify technical solutions.

## Errors Identified and Resolved

### 1. Base Image Pull Error

**Error:**

`pull access denied, repository does not exist`

**Root Cause:**

The Python base image name was misspelled in the Dockerfile.

**Before:**

```dockerfile
FROM pyhton:3.12-slim
```

**After:**

```dockerfile
FROM python:3.12-slim
```

**Result:** Docker successfully resolved the correct Python base image.

### 2. Missing File in Build Context

**Error:**

`"/requirment.txt": not found`

**Root Cause:**

The COPY instruction referenced an incorrectly spelled dependency filename.

**Before:**

```dockerfile
COPY requirment.txt .
```

**After:**

```dockerfile
COPY requirements.txt .
```

**Result:** Docker successfully located the dependency file and continued the build.

### 3. Missing Flask Dependency

**Error:**

`ModuleNotFoundError: No module named 'flask'`

**Root Cause:**

Flask was not included in the application's requirements file.

**Solution:**

Added Flask to requirements.txt and rebuilt the Docker image.

**Result:** The application successfully imported Flask and progressed to the next startup operation.

### 4. File Permission Error

**Error:**

`PermissionError: [Errno 13] Permission denied: '/app/logs'`

**Root Cause:**

The application was running as a non-root user that did not have permission to create the logs directory.

**Solution:**

```dockerfile
RUN useradd -m appuser \
    && mkdir -p logs \
    && chown -R appuser /app

USER appuser
```

**Result:** The application successfully started while retaining non-root container execution.

### 5. Network Binding Error

**Error:**

`curl: (56) Recv failure: Connection reset by peer`

**Root Cause:**

Flask was bound to the container's internal loopback interface, preventing access through the published Docker port.

**Before:**

```python
app.run(host="127.0.0.1", port=5000)
```

**After:**

```python
app.run(host="0.0.0.0", port=5000)
```

**Result:** Flask successfully listened on all container network interfaces.

### 6. Incorrect Port Mapping

**Error:**

`curl: (56) Recv failure: Connection reset by peer`

**Root Cause:**

Host port 5000 was mapped to container port 8000, although Flask was listening on port 5000.

**Incorrect mapping:**

```bash
docker run -p 5000:8000 flask-app:broken
```

**Correct mapping:**

```bash
docker run -p 5000:5000 flask-app:fixed
```

The Dockerfile was also updated to declare the correct application port:

```dockerfile
EXPOSE 5000
```

**Result:** HTTP requests successfully reached the Flask application.

## Final Corrected Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd -m appuser \
    && mkdir -p logs \
    && chown -R appuser /app

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
```

## Docker Compose Configuration

```yaml
services:
  web:
    build: .
    ports:
      - "5000:5000"
```

Docker Compose was used to automate image building, container creation, network configuration, and application startup.

## AI-Assisted Debugging Methodology

ChatGPT was used as a troubleshooting assistant throughout the project.

The debugging process followed five steps:

1. Capture the complete Docker error or container log.
2. Provide the error and relevant source code to ChatGPT.
3. Identify and understand the underlying cause.
4. Apply one targeted correction at a time.
5. Rebuild and independently verify the result.

Rather than applying all corrections simultaneously, each issue was investigated individually to understand how different failures affect the Docker build and container lifecycle.

AI-generated suggestions were evaluated against the actual terminal output before being applied.

## Image Optimization and Security

The following improvements were implemented:

- Used the Python 3.12 slim base image to avoid unnecessary packages.
- Installed Python dependencies with `--no-cache-dir`.
- Copied requirements.txt before application source files to improve Docker layer caching.
- Configured the container to run as a non-root user.
- Corrected application directory ownership.
- Used a versioned Python base image rather than the latest tag.

## Running the Application

Navigate to the corrected application directory.

```bash
cd fixed-flask
```

### Option 1: Docker

Build the image:

```bash
docker build -t flask-app:fixed .
```

Start the container:

```bash
docker run -d --name flask-app -p 5000:5000 flask-app:fixed
```

### Option 2: Docker Compose

Validate the configuration:

```bash
docker compose config
```

Build and start the application:

```bash
docker compose up --build -d
```

Check container status:

```bash
docker compose ps
```

Inspect application logs:

```bash
docker compose logs web
```

Test the HTTP endpoint:

```bash
curl -i http://localhost:5000
```

Stop the application:

```bash
docker compose down
```

When using GitHub Codespaces, open the forwarded port 5000 from the Ports panel to access the application in a browser.

## Final Verification Results

The corrected application was tested successfully in GitHub Codespaces.

| Verification | Result |
|---|---|
| Docker image build | Passed |
| Dependency installation | Passed |
| Container startup | Passed |
| File permissions | Passed |
| Network binding | Passed |
| Port mapping | Passed |
| Docker Compose | Passed |
| HTTP connectivity | 200 OK |
| Startup logs | No Python traceback observed |

### Verified Terminal Output

```text
NAME                 STATUS          PORTS
broken-flask-web-1   Up 2 minutes    0.0.0.0:5000->5000/tcp
```

```text
Running on all addresses (0.0.0.0)
Running on http://127.0.0.1:5000
```

```http
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.16
Content-Type: text/html; charset=utf-8
Content-Length: 31
```

## Key Takeaways

This project demonstrated that Docker troubleshooting requires understanding the relationship between the Dockerfile, build context, image dependencies, container permissions, and network configuration.

One of the most important lessons was distinguishing build-time failures from runtime and networking failures. A successful image build does not necessarily mean that an application is operational.

AI proved valuable in interpreting error messages and recommending targeted corrections. However, rebuilding the image, examining container logs, and testing HTTP connectivity remained essential for verifying each solution.

## Conclusion

All six identified Docker build, runtime, and networking errors were successfully resolved. The corrected Flask application was built, deployed, and verified using Docker Compose, returning an HTTP 200 OK response.

This exercise strengthened practical skills in containerization, systematic debugging, Docker configuration, and AI-assisted software development.
