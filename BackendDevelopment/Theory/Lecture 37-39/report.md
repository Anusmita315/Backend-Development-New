# Lectures 37–39: Deployment Environments, Containerization, and Docker

## 1. Objective

Implement one Student API in FastAPI and Express with the same route contract, package each application into a Docker image, run both applications as containers, and verify their responses.

Both APIs were implemented successfully. Separate Docker images were built for FastAPI and Express, both containers were started simultaneously, and all required API endpoints were verified successfully.

## 2. Technologies Used

- Python 3.9.6 for local development and Python 3.12-slim for the FastAPI Docker image.
- FastAPI 0.115.12 and Uvicorn 0.34.2.
- Node.js and Express 4.22.3.
- Docker Desktop 4.97.0 with Docker Engine 29.9.2.
- Docker CLI 29.9.2.
- Python unittest and urllib for API checks.
- cURL for manual HTTP testing.
- Docker images and containers for deployment.
- Docker Compose is not used in this project.

## 3. Deployment Environments

- **Local:** Both APIs were tested locally on ports 8000 and 3000.
- **Staging:** No staging environment or configuration is present.
- **Production:** No production deployment configuration is present.
- **Cloud:** No cloud host or managed container service is configured.
- **VPS:** No VPS deployment is configured.
- **Container:** Both applications were successfully packaged into Docker images and executed as containers.

A typical deployment pipeline promotes the same tested application from local development to staging and then production, with environment-specific settings and secrets kept outside the image. This project demonstrates local deployment and containerization using Docker.

## 4. Containerization Concepts

- **Dockerfile:** A set of instructions used to create a Docker image. The FastAPI Dockerfile uses `python:3.12-slim`, installs the required packages, copies the application, exposes port 8000, and starts Uvicorn. The Express Dockerfile uses `node:22-alpine`, installs dependencies with `npm ci --omit=dev`, copies the application, exposes port 3000, and starts the server.
- **Image:** A packaged application runtime created using `docker build`.
- **Container:** A running instance of a Docker image.
- **Registry:** A remote image store such as Docker Hub. This practical does not require pushing images to a registry.
- **Port mapping:** Connects a host port to a container port. FastAPI uses host port 8000 and Express uses host port 3000.
- **Volume:** A mechanism for persisting or sharing data outside a container. No volume is required for these in-memory examples.
- **.dockerignore:** Prevents unnecessary local files such as virtual environments, dependency folders, Git metadata, cache files, and `.env` files from being included in the Docker build context.

A container shares the host operating system kernel while isolating the application process. A virtual machine runs a separate guest operating system and generally requires more resources.

## 5. Project Structure

~~~text
Lecture 37-39/
├── README.md
├── report.md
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

## 6. FastAPI Implementation

`fastapi-app/main.py` creates a FastAPI application titled Student API - FastAPI. It defines two sample student records in memory and implements:

- `GET /`
- `GET /health`
- `GET /students`

The application does not use a database or student detail endpoint.

The `requirements.txt` file pins FastAPI 0.115.12 and Uvicorn 0.34.2.

The Dockerfile uses `python:3.12-slim`, installs the requirements, copies the application, exposes port 8000, and starts Uvicorn on `0.0.0.0:8000`.

FastAPI's built-in Swagger documentation is available at `/docs`.

## 7. Express Implementation

`express-app/server.js` creates an Express application with the same two student records and the same three API routes.

The root response identifies Express as the framework. The health and student responses follow the same API contract as the FastAPI implementation.

The server listens on `0.0.0.0` and uses `process.env.PORT` or port 3000.

The Express application also records request method, path, status, and response duration.

The Dockerfile uses `node:22-alpine`, installs dependencies using:

~~~bash
npm ci --omit=dev
~~~

and exposes port 3000.

The Express dependency tree was audited using:

~~~bash
npm audit --omit=dev
~~~

The audit reported zero vulnerabilities.

## 8. API Endpoints

Both applications implement the following routes:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application/framework status |
| GET | `/health` | Health check |
| GET | `/students` | List sample student records |

The `/health` response is:

~~~json
{"status":"healthy"}
~~~

The `/students` response contains two records:

~~~json
[
  {"id":1,"name":"Aarav","course":"Backend Development"},
  {"id":2,"name":"Diya","course":"Backend Development"}
]
~~~

The student-list response was verified successfully from both containers.

## 9. Docker Build and Run Process

Docker Desktop was successfully started and the Docker daemon became available.

The FastAPI image was built using:

~~~bash
docker build -t lecture37-fastapi:1.0 .
~~~

The Express image was built using:

~~~bash
docker build -t lecture37-express:1.0 .
~~~

Both builds completed successfully.

The resulting Docker images were:

~~~text
lecture37-fastapi:1.0
lecture37-express:1.0
~~~

The FastAPI container was started using:

~~~bash
docker run -d --name lecture37-fastapi -p 8000:8000 lecture37-fastapi:1.0
~~~

The Express container was started using:

~~~bash
docker run -d --name lecture37-express -p 3000:3000 lecture37-express:1.0
~~~

Both containers were running simultaneously.

## 10. Running Both Containers Together

The final Docker port mappings were:

- Host `8000` → FastAPI container `8000`
- Host `3000` → Express container `3000`

The running containers were verified using:

~~~bash
docker ps --filter "name=lecture37-"
~~~

The output showed:

~~~text
lecture37-express   0.0.0.0:3000->3000/tcp
lecture37-fastapi   0.0.0.0:8000->8000/tcp
~~~

Therefore, both Student API implementations were successfully running as Docker containers at the same time.

## 11. API Testing and Verification

### FastAPI Container

The root endpoint was tested using:

~~~bash
curl http://localhost:8000/
~~~

Response:

~~~json
{"application":"Student API","framework":"FastAPI","status":"running"}
~~~

The health endpoint was tested using:

~~~bash
curl http://localhost:8000/health
~~~

Response:

~~~json
{"status":"healthy"}
~~~

The student endpoint was tested using:

~~~bash
curl http://localhost:8000/students
~~~

Response:

~~~json
[
  {"id":1,"name":"Aarav","course":"Backend Development"},
  {"id":2,"name":"Diya","course":"Backend Development"}
]
~~~

### Express Container

The root endpoint was tested using:

~~~bash
curl http://localhost:3000/
~~~

Response:

~~~json
{"application":"Student API","framework":"Express","status":"running"}
~~~

The health endpoint was tested using:

~~~bash
curl http://localhost:3000/health
~~~

Response:

~~~json
{"status":"healthy"}
~~~

The student endpoint was tested using:

~~~bash
curl http://localhost:3000/students
~~~

Response:

~~~json
[
  {"id":1,"name":"Aarav","course":"Backend Development"},
  {"id":2,"name":"Diya","course":"Backend Development"}
]
~~~

All six required container API checks returned HTTP 200 responses.

## 12. Docker Logs and Verification

The FastAPI container logs showed successful application startup and successful requests:

~~~text
Started server process [1]
Waiting for application startup.
Application startup complete.
Uvicorn running on http://0.0.0.0:8000
GET / HTTP/1.1 200 OK
GET /health HTTP/1.1 200 OK
GET /students HTTP/1.1 200 OK
~~~

The Express container logs showed:

~~~text
student-api-express@1.0.0 start
node server.js
Student API (Express) listening on 0.0.0.0:3000
GET / 200
GET /health 200
GET /students 200
~~~

These logs confirm that both applications started correctly inside their respective containers and successfully processed the required requests.

## 13. Docker Troubleshooting

Initially, Docker commands failed because the Docker daemon was not available through the Docker socket.

The issue was investigated by checking the Docker installation and starting Docker Desktop using:

~~~bash
open -a Docker
~~~

After Docker Desktop started successfully, `docker version` showed both the Docker client and Docker server.

The Docker daemon then became available and the image build and container execution steps were completed successfully.

The final Docker environment was:

- Docker Desktop: 4.97.0
- Docker Engine: 29.9.2
- Architecture: linux/arm64

No port conflict occurred for the FastAPI and Express containers because they use different host ports.

## 14. Security and Best Practices

- No passwords, API keys, or credentials are stored in the Dockerfiles or API source code.
- `.dockerignore` excludes `.env`, Git metadata, local dependency folders, and cache files.
- Express accepts port configuration through the `PORT` environment variable.
- Both servers bind to `0.0.0.0` inside their containers.
- Python dependencies are pinned.
- Express dependencies are locked through `package-lock.json`.
- The Express production dependency tree was checked using `npm audit --omit=dev`.
- Production secrets should be stored using environment variables or a secret manager instead of source code or Docker image layers.
- Sample student data is stored in memory and should not be treated as persistent production data.
- Docker images should be kept small and unnecessary files should be excluded from the build context.

## 15. Testing Checklist

- [x] FastAPI implementation created.
- [x] Express implementation created with the same API contract.
- [x] Separate Dockerfiles created.
- [x] Separate `.dockerignore` files created.
- [x] FastAPI Docker image built successfully.
- [x] Express Docker image built successfully.
- [x] FastAPI Docker container started successfully.
- [x] Express Docker container started successfully.
- [x] Both Docker containers running simultaneously.
- [x] `/` endpoint verified for both containers.
- [x] `/health` endpoint verified for both containers.
- [x] `/students` endpoint verified for both containers.
- [x] Docker logs inspected.
- [x] Docker image list verified.
- [x] Docker container list verified.
- [x] FastAPI `/docs` verified.
- [x] Express dependency audit reported zero vulnerabilities.

## 16. Screenshots / Evidence

The following screenshots are recommended for the practical submission:

1. `docker version` showing Docker Client and Server.
2. FastAPI Docker image build showing successful completion.
3. Express Docker image build showing successful completion.
4. `docker images` showing both `lecture37-fastapi:1.0` and `lecture37-express:1.0`.
5. `docker ps` showing both containers running.
6. FastAPI `/` response.
7. FastAPI `/health` response.
8. FastAPI `/students` response.
9. Express `/` response.
10. Express `/health` response.
11. Express `/students` response.
12. FastAPI Docker logs.
13. Express Docker logs.
14. FastAPI `/docs` page.

These screenshots provide evidence that the applications were not only implemented but also successfully containerized, deployed, and tested.

## 17. Learning Outcomes

This practical demonstrates:

- Different deployment environments and their purposes.
- The difference between Docker containers and virtual machines.
- Dockerfiles and Docker image creation.
- Running application containers with port mapping.
- Building equivalent APIs using FastAPI and Express.
- Running multiple containers simultaneously.
- Verifying containerized applications using cURL.
- Inspecting Docker images, containers, and logs.
- Applying basic Docker security and dependency-management practices.

## 18. Conclusion

The Lectures 37–39 practical was successfully completed.

Two equivalent Student APIs were implemented using FastAPI and Express. Each application was packaged into its own Docker image, and both containers were successfully run simultaneously using separate host ports.

The required `/`, `/health`, and `/students` endpoints were verified successfully for both containers, returning HTTP 200 responses. Docker images, running containers, and application logs were also inspected successfully.

The practical therefore demonstrates the complete workflow from application development to Docker image creation, container execution, port mapping, testing, and basic troubleshooting.
