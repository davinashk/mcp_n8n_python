import os
import requests

class N8NClient:
    def __init__(self):
        self.base_url = os.getenv("N8N_BASE_URL")
        self.patient_service_endpoint = os.getenv("N8N_PATIENT_SERVICE_ENDPOINT")

    def patient_service(self, payload: dict):
    
        url = f"{self.base_url}/{self.patient_service_endpoint}"
        #payload = {"nhs_number": nhs_number}

        try:
            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()
            if not response.text.strip():
                return {"ok": True, "status_code": response.status_code}
            try:
                return response.json()
            except ValueError:
                return {"ok": True, "status_code": response.status_code, "text": response.text}
            #return payload
        except Exception as e:
            return {"error": str(e)}
