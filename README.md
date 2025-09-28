# FastAPI + S3 (MinIO) Example

This project demonstrates a simple FastAPI application that interacts with MinIO, a local S3-compatible object storage server. Using boto3, the AWS S3 Python SDK, the application provides FastAPI endpoints to upload, list, download, and delete files in a local bucket. The project is fully containerized with Docker for both MinIO and FastAPI.

<br>

## **Project Structure**

```
fastapi-s3/
│
├─ app/
│ └─ main.py # FastAPI application
│
├─ Dockerfile # Builds FastAPI Docker image
├─ requirements.txt # Python dependencies
```

<br>

## **Prerequisites**

- Docker installed (for both MinIO and FastAPI containers)
- Python 3.11+ (optional, only if you want to run FastAPI outside Docker)
- `pip` (optional, for local FastAPI)

<br>
<br>

## **Steps to set-up project***



### **Step 1**: Start MinIO (Local S3 Server)

Run the following Docker command:

```bash
docker run -p 9000:9000 -p 9001:9001 \
  -e MINIO_ROOT_USER=minioadmin \
  -e MINIO_ROOT_PASSWORD=minioadmin \
  --name minio \
  -v minio_data:/data \
  minio/minio server /data --console-address ":9001"
```


* S3 API: http://localhost:9000
* MinIO Console: http://localhost:9001
* Credentials:
  > User: minioadmin,
  > Password: minioadmin


<br>

### **Step 2**: Build and Run FastAPI Application

1. Build Docker Image

```bash
docker build -t fastapi-s3 .
```


2. Run FastAPI container

```bash
docker run -p 8000:8000 --name fastapi-s3 fastapi-s3
```
FastAPI will be available at: http://localhost:8000/docs

<br>

### **Step 3**: Test FastAPI Endpoints
Use the Swagger UI at http://localhost:8000/docs or curl:

| Endpoint               | Method | Description                  |
| ---------------------- | ------ | ---------------------------- |
| `/upload/`             | POST   | Upload a text file           |
| `/list/`               | GET    | List all files in `mybucket` |
| `/download/{filename}` | GET    | Download a specific file     |
| `/delete/{filename}`   | DELETE | Delete a specific file       |

<br>

### **Step 4**: Notes
- FastAPI connects to MinIO at: http://host.docker.internal:9000 (Windows)
- On Linux, replace with the Docker network alias or container name.
- Keys can include paths: "folder/file.txt" for organizing files.