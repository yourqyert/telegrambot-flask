import requests
from typing import List, Optional, Dict, Any
from config import Config
from bot.domain.models import EmployeeEntity

class EmployeeService:
    def __init__(self):
        self.base_url = Config.BACKEND_URL

    def get_all_employees(self) -> List[EmployeeEntity]:
        try:
            response = requests.get(f"{self.base_url}/employees", timeout=5)
            response.raise_for_status()
            data = response.json()
            return [
                EmployeeEntity(
                    emp_id=emp.get("id"),
                    name=emp.get("name"),
                    salary=emp.get("salary"),
                    department=emp.get("department"),
                    worked_since=emp.get("worked_since")
                )
                for emp in data
            ]
        except Exception as e:
            print(f"Failed to fetch employees: {e}")
            return []

    def create_employee(self, name: str, salary: int, department: str, worked_since: int) -> Optional[EmployeeEntity]:
        payload = {
            "name": name,
            "salary": salary,
            "department": department,
            "worked_since": worked_since
        }
        try:
            response = requests.post(f"{self.base_url}/employees", json=payload, timeout=5)
            response.raise_for_status()
            data = response.json()
            emp_data = data.get("employee", {})
            return EmployeeEntity(
                emp_id=emp_data.get("id"),
                name=emp_data.get("name"),
                salary=emp_data.get("salary"),
                department=emp_data.get("department"),
                worked_since=emp_data.get("worked_since")
            )
        except Exception as e:
            print(f"Failed to create employee: {e}")
            return None
