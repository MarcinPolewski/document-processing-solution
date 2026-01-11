from __future__ import annotations  
from dotenv import load_dotenv
_ = load_dotenv("/run/secrets/chainlit_auth_config")


from typing import TYPE_CHECKING

from fastapi import FastAPI
from chainlit.utils import mount_chainlit
import sys
from pathlib import Path
import uvicorn
from logging import getLogger
from dependency_injector.wiring import inject, Provide
from container import Container 

if TYPE_CHECKING:
    from config import AppConfig

logger = getLogger(__name__)

# Add the src directory to the Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

app = FastAPI()

def wire_dependencies():
    from container import inject_dependencies

    inject_dependencies()
    logger.info("Dependencies injected successfully.")


def setup_app() -> FastAPI:
    app = FastAPI()
    mount_chainlit(app=app, target="src/api/chainlit_interface.py", path="/chat")    
    return app

@inject 
def run_app(app: FastAPI, app_config: AppConfig = Provide[Container.app_config]):
    uvicorn.run(app, host=app_config.host, port=app_config.port)

def main():
    wire_dependencies()
    app: FastAPI = setup_app()
    run_app(app)


if __name__ == '__main__':
    main()


