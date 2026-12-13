# Docker Lab

Two small projects to show I understand the basics of Docker: images, containers, volumes, ports,
multi-stage builds, networks and Docker Compose.

**Author:** Janhavi Amberkar | MCA, FAMT Ratnagiri
**Learned from:** TrainWithShubham DevOps / Docker content (Hindi) and the Docker docs
**Needs:** Docker Desktop (with WSL2) or Docker Engine on Ubuntu

```
docker-lab/
|-- 01-docker-basics/       # Project 1: one container (image, container, volume)
|   |-- app.py              # reads sales.csv and prints revenue by region
|   |-- Dockerfile
|   |-- .dockerignore
|   `-- data/sales.csv
`-- 02-sales-dashboard/     # Project 2: web app + Redis with Docker Compose
    |-- app.py              # Flask dashboard, /api/revenue, /health, visit counter
    |-- requirements.txt
    |-- Dockerfile          # multi-stage build
    |-- docker-compose.yml  # 2 services, 1 network, 1 volume
    |-- .dockerignore
    `-- data/sales.csv
```

## Check Docker first
```bash
docker --version
docker compose version
docker run hello-world
```

## Project 1: Docker basics (one container)
**Idea:** package a small Python program with its data into an image, then run it as a container.
```bash
cd 01-docker-basics

docker build -t sales-basics:1.0 .          # build the image from the Dockerfile
docker images                               # see the image
docker run --name sales1 sales-basics:1.0   # run it: prints revenue by region
docker ps -a                                # see the stopped container

# run again, but use a data file from my own computer (bind mount / volume)
docker run --rm -v "$(pwd)/data:/app/data" sales-basics:1.0

# run with an environment variable
docker run --rm -e DATA_FILE=data/sales.csv sales-basics:1.0

# look inside a container
docker run -it --rm sales-basics:1.0 bash   # type: ls, cat app.py, exit

# clean up
docker rm sales1
docker rmi sales-basics:1.0
```
**What it shows:** image vs container, Dockerfile steps (FROM, WORKDIR, COPY, CMD), `-v` volume,
`-e` environment variable, `-it` interactive mode, `--rm` auto-delete.

## Project 2: Sales dashboard (Docker Compose, 2 containers)
**Idea:** a Flask web container and a Redis container talk to each other. Redis counts page visits.
```bash
cd 02-sales-dashboard

docker compose up -d --build        # build and start both containers in the background
docker compose ps                   # both services should be "running"
```
Open **http://localhost:5000** in your browser. Refresh a few times and the visit count goes up.
Also try http://localhost:5000/api/revenue and http://localhost:5000/health

```bash
docker compose logs web             # see the web container logs
docker compose exec web ls /app     # run a command inside the web container
docker compose exec redis redis-cli get visits   # read the counter from Redis

# prove that the volume keeps data
docker compose down                 # stop and remove containers (volume stays)
docker compose up -d
# open the page again: the visit count continues from the old number

docker volume ls                    # see the named volume (redis-data)
docker network ls                   # see the network created by Compose

# full clean up (also deletes the volume)
docker compose down -v
```
**What it shows:** multi-stage Dockerfile (small final image, runs as non-root user), port mapping
(`5000:5000`), two services talking over a Docker network by service name (`redis`), a named volume,
`depends_on`, and the Compose commands `up`, `ps`, `logs`, `exec`, `down`.

## Docker commands I used
| Command | What it does |
|---|---|
| `docker build -t name:tag .` | Builds an image from a Dockerfile |
| `docker images` | Lists images |
| `docker run` | Creates and starts a container |
| `docker run -d`, `-p`, `-v`, `-e`, `--rm`, `--name` | Background, port, volume, env variable, auto delete, name |
| `docker ps`, `docker ps -a` | Running containers, all containers |
| `docker logs`, `docker exec -it` | See logs, enter a container |
| `docker stop`, `docker rm`, `docker rmi` | Stop, remove container, remove image |
| `docker volume ls`, `docker network ls` | Lists volumes and networks |
| `docker compose up -d --build` | Starts all services |
| `docker compose ps`, `logs`, `exec` | Check, read logs, run commands |
| `docker compose down`, `down -v` | Stop and remove (and delete volumes) |

## Key ideas in simple words
- **Image:** a ready package (code + libraries + settings). It does not run by itself.
- **Container:** a running copy of an image.
- **Dockerfile:** the recipe to build an image.
- **Volume:** a place outside the container that keeps data after the container is deleted.
- **Port mapping:** `-p 5000:5000` connects a port on my PC to a port in the container.
- **Network:** lets containers talk to each other by name.
- **Docker Compose:** runs many containers together from one `docker-compose.yml` file.
- **Multi-stage build:** build in one stage and copy only what is needed into a small final image.

## Screenshots (run on Ubuntu, WSL2)
**Project 1: one container**

![build and run](screenshots/p1_build_and_run.png)
![volume and shell](screenshots/p1_volume_and_shell.png)

**Project 2: Docker Compose (Flask + Redis)**

![compose up and ps](screenshots/p2_compose_up_ps.png)
![logs, volume, network](screenshots/p2_logs_volume_network.png)
![dashboard](screenshots/p2_dashboard.png)
![api revenue](screenshots/p2_api_revenue.png)
![health](screenshots/p2_health.png)
![redis count](screenshots/p2_redis_count.png)
![count continues after restart](screenshots/p2_count_after_restart.png)
