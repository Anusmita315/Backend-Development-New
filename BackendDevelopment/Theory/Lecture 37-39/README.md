# Lectures 37–39 Practical: Student API with FastAPI, Express, and Docker

## 1. Project Objective

Implement the same small Student API with FastAPI and Express, package each app in its own Docker image, and verify that both implementations follow the same API contract.

The API code and container definitions are complete. Both applications were started as local host processes and passed the eight-check API test suite. Docker image builds and container runs could not be completed because the Docker daemon is unavailable on this machine; the attempted commands and actual error are recorded below.

## 2. Technologies

- Python 3.9.6 used for local verification; the image uses Python 3.12-slim.
- FastAPI 0.115.12 and Uvicorn 0.34.2, pinned in requirements.txt.
- Node.js and Express 4.22.3, pinned in package.json and package-lock.json.
- Dockerfiles and Docker CLI.
- Python unittest and urllib for endpoint checks.
- cURL for manual HTTP checks.
- Docker Compose configuration is not included; individual docker run commands are provided.

## 3. Project Structure

~~~text
Lecture 37-39/
├── README.md
├── test_api.py
├── fastapi-app/
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
└── express-app/
    ├── .dockerignore
    ├── Dockerfile
    ├── package.json
    ├── package-lock.json
    └── server.js
~~~

## 4. FastAPI Setup

The FastAPI app is in fastapi-app/main.py. It defines an in-memory list with two students and returns JSON from the root, health, and student-list routes. The API has no database and does not persist changes.

Dependencies are pinned in fastapi-app/requirements.txt. To run locally from the project folder:

~~~bash
cd fastapi-app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
~~~

The Dockerfile uses python:3.12-slim, installs the pinned requirements, copies main.py, exposes container port 8000, and starts Uvicorn on 0.0.0.0:8000. The FastAPI .dockerignore excludes Python caches, virtual environments, Git metadata, and .env files.

FastAPI's Uvicorn access log records requests and status codes. Its interactive documentation is available at /docs.

## 5. Express Setup

The Express app is in express-app/server.js. It provides the same student data and route responses as the FastAPI app. Express listens on 0.0.0.0 and uses process.env.PORT or port 3000. A small middleware logs method, path, status, and elapsed time.

The dependency is pinned to Express 4.22.3. package-lock.json is included and the Dockerfile uses npm ci --omit=dev for a repeatable installation. To run locally from the project folder:

~~~bash
cd express-app
npm ci
npm start
~~~

The Dockerfile uses node:22-alpine, installs production dependencies from the lockfile, exposes container port 3000, and starts the app with npm start. The Express .dockerignore excludes node_modules, npm cache, Git metadata, logs, and .env files.

## 6. API Contract

Both applications return HTTP 200 for the following successful GET routes:

| Method | Endpoint | Purpose | Response |
|---|---|---|---|
| GET | / | Application name, framework, and running status | JSON; framework differs between FastAPI and Express |
| GET | /health | Health status | {"status":"healthy"} |
| GET | /students | Student records | Same two-record JSON list in both apps |

The student list contains Aarav and Diya, each with an ID and Backend Development course.

## 7. Build, Run, and Port Mapping

From the Lecture 37-39 folder, the intended image build commands are:

~~~bash
docker build -t student-api-fastapi:1.0 ./fastapi-app
docker build -t student-api-express:1.0 ./express-app
~~~

The intended detached container commands are:

~~~bash
docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
docker run -d --name student-express -p 3000:3000 student-api-express:1.0
~~~

The -p option publishes a host port to a container port:

- Host port 8000 maps to FastAPI container port 8000.
- Host port 3000 maps to Express container port 3000.

These Docker commands were attempted, but the Docker daemon could not be reached. No images or containers were created on this machine. The intended image names and tags above are configuration targets, not proof of a completed build.

## 8. API Testing

The reusable test script uses Python's built-in unittest and urllib. Start both apps on ports 8000 and 3000, then run from this folder:

~~~bash
python3 test_api.py
~~~

The eight tests check the two root responses, both health responses, both student lists, that the student-list contract matches, and FastAPI /docs. The verified local run completed 8 tests in 0.050 seconds with OK.

The following cURL requests were also run locally; all returned HTTP 200 with the expected JSON. FastAPI /docs returned HTTP 200 and its Swagger UI HTML:

~~~bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/students
curl http://127.0.0.1:3000/
curl http://127.0.0.1:3000/health
curl http://127.0.0.1:3000/students
curl http://127.0.0.1:8000/docs
~~~

The tests used local host processes, not Docker containers. Their results therefore verify the API implementations but do not verify Docker networking or image behavior.

## 9. Docker Inspection and Cleanup Commands

After Docker is working and the containers have been started, use:

~~~bash
docker images
docker ps
docker logs student-fastapi
docker logs student-express
~~~

To stop and remove containers after testing:

~~~bash
docker stop student-fastapi student-express
docker rm student-fastapi student-express
~~~

These inspection and cleanup commands were not successful or run against containers in this environment because no Docker daemon was available and the containers were never created.

## 10. Actual Troubleshooting Notes

1. **Docker daemon unavailable:** Docker CLI version 29.9.2 is installed, but docker info and build/run commands failed because the socket at /Users/anusmitajha/.docker/run/docker.sock does not exist. Docker Desktop launch attempts failed with kLSNoExecutableErr because the app bundle is missing its launch executable. No image build, docker images listing, container status, or Docker logs could be verified. Repair or reinstall Docker Desktop, start it, confirm docker info succeeds, and then rerun the build/run commands above.
2. **npm cache permissions:** The default npm cache was not writable because it contains root-owned files. Package-lock generation succeeded using a project-local temporary cache. The npm cache was excluded from the Docker build context and removed after verification.
3. **Dependency audit:** The initial Express 4.21.2 dependency tree reported advisories. Express was updated to pinned version 4.22.3, package-lock.json was refreshed, and npm audit --omit=dev reported zero vulnerabilities.
4. **Ports:** No local port conflict was encountered during API testing. Docker port publication remains unverified.

## 11. Security and Best Practices

- No passwords, API keys, or runtime secrets are embedded in either image definition.
- Both .dockerignore files exclude .env and .git; each also omits local dependency or bytecode directories from its build context.
- Express reads its port from the PORT environment variable, with 3000 as the default.
- FastAPI and Express bind to 0.0.0.0 inside their container, as required for published container ports.
- Python dependencies are pinned. Express is pinned and its transitive dependencies are recorded in package-lock.json.
- Docker Hub, secret values, and registry publication are not configured in this practical.
- Student records are sample in-memory data, not production personal data storage.

## 12. Verification Checklist

- [x] FastAPI app and routes implemented.
- [x] Express app and matching routes implemented.
- [x] Separate Dockerfiles and .dockerignore files created.
- [x] FastAPI and Express tested together as local processes; 8 API tests passed.
- [x] FastAPI /docs returned HTTP 200.
- [x] Express dependency audit reported zero vulnerabilities after updating the pin.
- [ ] Docker daemon operational.
- [ ] FastAPI and Express images built.
- [ ] Both Docker containers running simultaneously.
- [ ] Docker images, container status, and container logs inspected.
- [ ] API tests repeated against the Docker-published ports.
- [ ] Screenshots captured.

## 13. Screenshots and Evidence

No screenshots were created or found in the project. For the academic submission, capture Docker version/daemon status, each successful image build, docker images, docker ps showing both containers, both /health and /students responses, Docker logs, and FastAPI /docs. The local API test output can also be captured, but it should be labeled as host-process testing rather than container testing.

## 14. Result

The FastAPI and Express implementations are complete and their API contracts passed eight local HTTP tests. The Dockerfiles, ignore files, and build/run instructions are present. Docker image creation and simultaneous container execution remain unverified because Docker Desktop cannot start and the Docker daemon socket is missing.
