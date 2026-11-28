# Changelog
A simple, deployed Django project for messing around in.
This project is a sandbox to test new ideas in a real, but low-stakes environment.

## Deployment
The app is containerized with Docker.
```bash
docker compose up --build -d
```

The site is served on 127.0.0.1:5001 and static files on 127.0.0.1:5002.
Example NGINX config.
```conf
server {
    listen 80;
    server_name your.domain.com;

    location = /favicon.ico { access_log off; log_not_found off; }

    location /static/ {
        proxy_pass http://127.0.0.1:5002;
        proxy_set_header Host $host;
    }

    location / {
        include proxy_params;
        proxy_pass http://127.0.0.1:5001;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```
