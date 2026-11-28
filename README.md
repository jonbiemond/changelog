# Changelog
A simple, deployed Django project for messing around in.
This project is a sandbox to test new ideas in a real, but low-stakes environment.

## Deployment
The app is containerized with Docker.
```bash
docker compose up --build -d
```

### First time
Before the first run create a directory for static files that appuser may write to.
```bash
mkdir ./static
```

#### macOS
```bash
mkdir ./static
sudo chmod -R 777 ./static
```
