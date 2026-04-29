from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from pathlib import Path

from utils.http_client import N8NClient

load_dotenv(dotenv_path=Path(__file__).with_name(".env"))

client = N8NClient()
server = FastMCP(name="n8n-mcp-python")


@server.tool()
def get_patient(nhs_number: str):
    return client.patient_service({
        "action": "get_patient",
        "nhs_number": nhs_number
    })

@server.tool()
def get_conditions(nhs_number: str):
    return client.patient_service({
        "action": "get_conditions",
        "nhs_number": nhs_number
    })

@server.tool()
def search_patient(name: str):
    return client.patient_service({
        "action": "search_patient",
        "name": name
    })

@server.tool()
def get_patient_from_db(nhs_number: str):
    return client.patient_service({
        "action": "get_patient_from_db",
        "nhs_number": nhs_number
    })

@server.tool()
def get_conditions_from_db(nhs_number: str):
    return client.patient_service({
        "action": "get_conditions_from_db",
        "nhs_number": nhs_number
    })

@server.tool()
def search_patient_in_db(name: str):
    return client.patient_service({
        "action": "search_patient_in_db",
        "name": name
    })

@server.tool()
def summarise_patient(name: str, age: int, conditions: list[str]):
    return client.patient_service({
        "action": "summarise_patient",
        "payload": {
            "name": name,
            "age": age,
            "conditions": conditions
        }
    })



if __name__ == "__main__":
    server.run()