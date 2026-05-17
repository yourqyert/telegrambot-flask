class BotUser:
    def __init__(self, user_id: int, username: str):
        self._user_id = user_id
        self._username = username

    @property
    def user_id(self) -> int:
        return self._user_id

    @property
    def username(self) -> str:
        return self._username

    @username.setter
    def username(self, new_username: str):
        self._username = new_username

    def greet(self) -> str:
        return f"Hello, {self.username}!"

    def __str__(self) -> str:
        return f"BotUser(ID: {self.user_id}, Username: @{self.username})"


class AdminBotUser(BotUser):
    def __init__(self, user_id: int, username: str, admin_level: int = 1):
        super().__init__(user_id, username)
        self._admin_level = admin_level

    @property
    def admin_level(self) -> int:
        return self._admin_level

    def get_privileges(self) -> str:
        return f"Admin level {self.admin_level} privileges granted."

    def __str__(self) -> str:
        return f"AdminBotUser(ID: {self.user_id}, Username: @{self.username}, Level: {self.admin_level})"

class EmployeeEntity:
    def __init__(self, emp_id: int, name: str, salary: int, department: str, worked_since: int):
        self.id = emp_id
        self.name = name
        self.salary = salary
        self.department = department
        self.worked_since = worked_since

    def __str__(self) -> str:
        return f"Employee #{self.id}: {self.name} (Dept: {self.department}, Salary: {self.salary})"
