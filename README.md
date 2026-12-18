# fastapi-s3-local

*Last reviewed 2026-12-18 23:23, at `9209a24`.*

FastAPI app that uploads, lists, downloads and deletes text files in an S3 bucket. It is published on Docker Hub as [`jimmygian/fastapi-s3-local`](https://hub.docker.com/r/jimmygian/fastapi-s3-local).

## Run

1. Start an S3 server on port 9000 first, because the app connects to it at startup:

```bash
docker run -d -p 9000:9090 adobe/s3mock
```

2. Start the app:

```bash
docker run -p 8000:8000 --add-host=host.docker.internal:host-gateway jimmygian/fastapi-s3-local
```

3. Open http://localhost:8000/docs to try it.

## Build from source

```bash
docker build -t jimmygian/fastapi-s3-local .
```

## Endpoints

| Endpoint | Method | What it does |
|---|---|---|
| `/upload/` | POST | Upload a text file |
| `/list/` | GET | List files |
| `/download/{filename}` | GET | Download a file |
| `/delete/{filename}` | DELETE | Delete a file |

## Notes

- The app reaches the S3 server at `http://host.docker.internal:9000` with access key `minioadmin` and secret `minioadmin`, because those values are set in `app/main.py`.
- The `--add-host` flag is in the run command because Linux Docker does not define `host.docker.internal` on its own.
- Files go into the bucket `mybucket2`, which the app creates at startup.
