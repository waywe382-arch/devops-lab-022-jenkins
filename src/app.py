import os
import json

def get_status():
    environment = os.getenv("APP_ENV", "development")
    version = os.getenv("APP_VERSION", "0.1.0")

    return {
        "application": "Lab 022 Advanced Jenkins",
        "environment": environment,
        "version": version,
        "status": "running"
    }

if __name__ == "__main__":
    print(json.dumps(get_status(), indent=4))
