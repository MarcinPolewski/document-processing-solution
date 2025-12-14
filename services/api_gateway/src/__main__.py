import sys
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))


def wire_dependencies():
    from container import inject_dependencies 

    inject_dependencies()


def main():
    from fastapi import FastAPI
    import uvicorn
    from api.documents import router

    wire_dependencies()

    app = FastAPI()
    app.include_router(router)

    uvicorn.run(app, host='0.0.0.0', port=8123)


if __name__ == '__main__':
    main()
