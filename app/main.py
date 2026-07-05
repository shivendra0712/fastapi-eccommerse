from fastapi import FastAPI, HTTPException
import os 
from datetime import datetime
app = FastAPI()


@app.get("/filedetails")
def read_root():
    file_path = "app/data.txt"
    try:
        if not os.path.exists(file_path):
            raise HTTPException(
                status_code=404,
                detail="File not found"
            )
        with open("file_path", "r") as f:
            data = f.read()
        file_stats = os.stat(file_path)

        return {
            "file_name": os.path.basename(file_path),
            "size_bytes": file_stats.st_size,
            "created_at": datetime.fromtimestamp(file_stats.st_ctime),
            "modified_at": datetime.fromtimestamp(file_stats.st_mtime),
        }
    except PermissionError:
        raise HTTPException(
            status_code=403,
            detail="Permission denied while accessing the file."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )
    


@app.get("/")
def root():
    return {"Hello": "World"}



