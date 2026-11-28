# Changelog
A simple, deployed Django project for messing around in.
This project is a sandbox to test new ideas in a real, but low-stakes environment.

## Deployment
The app is containerized with Docker.
```bash
docker compose up
```

### macOS
To run the container on macOS it must have write access to `./static`.
```bash
mkdir ./static
sudo chmod -R 777 ./static
```
