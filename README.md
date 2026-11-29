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
Easily deploy with Coolify. First deploy a SQLite database.
1. Select "New Resource" and choose SQLite.
2. Configure with "app.sqlite" in database files.
3. Start the service.
4. Copy the volume name from "Persistent Storage".

Configure the app resource.
1. Select "New Resource" and choose Docker Compose.
2. Paste in `coolify.yml`.
3. Replace "volume-name" with the volume copied from the SQLite service.
4. Create Service and Deploy.
