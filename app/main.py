from fastapi import FastAPI, UploadFile, File, HTTPException
import boto3
from botocore.client import Config

s3 = boto3.client(
    "s3",
    endpoint_url="http://host.docker.internal:9000",
    aws_access_key_id="minioadmin",
    aws_secret_access_key="minioadmin",
    config=Config(signature_version="s3v4"),
    region_name="us-east-1"
)

BUCKET_NAME = "mybucket2"

# Ensure bucket exists
try:
    s3.head_bucket(Bucket=BUCKET_NAME)
except s3.exceptions.ClientError:
    s3.create_bucket(Bucket=BUCKET_NAME)
    
app = FastAPI()

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    try:
        content = await file.read()
        s3.put_object(Bucket=BUCKET_NAME, Key=file.filename, Body=content)
        return {"filename": file.filename, "message": "Uploaded successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/list/")
def list_files():
    try:
        response = s3.list_objects_v2(Bucket=BUCKET_NAME)
        files = [obj["Key"] for obj in response.get("Contents", [])]
        return {"files": files}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download/{filename}")
def download_file(filename: str):
    try:
        obj = s3.get_object(Bucket=BUCKET_NAME, Key=filename)
        content = obj["Body"].read().decode()
        return {"filename": filename, "content": content}
    except s3.exceptions.NoSuchKey:
        raise HTTPException(status_code=404, detail="File not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/delete/{filename}")
def delete_file(filename: str):
    try:
        s3.delete_object(Bucket=BUCKET_NAME, Key=filename)
        return {"filename": filename, "message": "Deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
