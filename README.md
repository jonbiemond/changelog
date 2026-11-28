# Changelog
A simple, deployed Django project for messing around in.
This project is a sandbox to test new ideas in a real, but low-stakes environment.

## Deployment
The app is containerized with Docker.
```bash
docker compose up --build -d
```

The site is served on 127.0.0.1:5001. Example NGINX config.
```conf
server {
    listen 80;
    server_name your.domain.com;

    location = /favicon.ico { access_log off; log_not_found off; }

    location / {
        include proxy_params;
        proxy_pass http://127.0.0.1:5001;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Coolify
Easily deploy with Coolify.
1. Create a new project.
2. Create a new resource.
3. Choose **Public Repository**.
4. Paste in the link of the remote repo.
5. Change **Docker Compose Location** to `coolify.yml`.
6. Continue and deploy.
