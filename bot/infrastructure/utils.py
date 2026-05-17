import re
import functools
from typing import Generator

def log_command(func):
    @functools.wraps(func)
    async def wrapper(update, context, *args, **kwargs):
        user_id = update.effective_user.id
        command_name = update.message.text.split()[0] if update.message and update.message.text else func.__name__
        print(f"LOG / User {user_id} executed command: {command_name}")
        return await func(update, context, *args, **kwargs)
    return wrapper

def fact_generator() -> Generator[str, None, None]:
    facts = [
        "Fact 1: The company was founded in 2020.",
        "Fact 2: We have over 500 employees worldwide.",
        "Fact 3: The IT department is the largest department.",
        "Fact 4: We process thousands of employee records daily.",
        "Fact 5: The maximum salary allowed in our system is 50,000,000."
    ]
    for fact in facts:
        yield fact

    while True:
        yield "That's all the facts for now! Check back later."

def validate_email(email: str) -> bool:
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(pattern, email))

def validate_salary(salary_str: str) -> bool:
    pattern = r"^\d+$"
    return bool(re.match(pattern, salary_str))
