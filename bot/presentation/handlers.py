from telegram import Update
from telegram.ext import ContextTypes
from bot.domain.models import BotUser, AdminBotUser
from bot.infrastructure.utils import log_command, fact_generator, validate_email, validate_salary
from bot.application.services import EmployeeService

facts_gen = fact_generator()
employee_service = EmployeeService()

registered_users = {}

@log_command
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id
    username = user.username or user.first_name
    
    if user_id not in registered_users:
        bot_user = BotUser(user_id=user_id, username=username)
        registered_users[user_id] = bot_user
        welcome_text = f"Welcome, {username}! You have been registered in the system.\nUse /help to see available commands."
    else:
        bot_user = registered_users[user_id]
        welcome_text = f"Welcome back, {bot_user.username}!\nUse /help to see available commands."
        
    await update.message.reply_text(welcome_text)

@log_command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "Available commands:\n"
        "/start - Register and welcome\n"
        "/help - Show this message\n"
        "/echo <text> - Reply with your text\n"
        "/save <name> <salary> <dept> <year> - Save employee\n"
        "/list - List all employees\n"
        "/fact - Get a company fact\n"
        "/validate <email> - Validate an email address\n"
        "/about - Show Bot OOP classes info\n"
        "/custom - (Bonus) Show system stats\n"
    )
    await update.message.reply_text(help_text)

@log_command
async def echo_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Please provide text to echo. Usage: /echo <text>")
        return
    text = " ".join(context.args)
    await update.message.reply_text(text)

@log_command
async def save_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 4:
        await update.message.reply_text("Usage: /save <name> <salary> <dept> <year>")
        return
    
    name = context.args[0]
    salary_str = context.args[1]
    dept = context.args[2]
    year_str = context.args[3]
    
    if not validate_salary(salary_str) or not validate_salary(year_str):
        await update.message.reply_text("Salary and Year must be numbers.")
        return
        
    salary = int(salary_str)
    year = int(year_str)
    
    emp = employee_service.create_employee(name, salary, dept, year)
    if emp:
        await update.message.reply_text(f"Successfully saved!\n{emp}")
    else:
        await update.message.reply_text("Failed to save employee to backend. Is the backend running?")

@log_command
async def list_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    employees = employee_service.get_all_employees()
    if not employees:
        await update.message.reply_text("No employees found or backend is down.")
        return
        
    text = "Employee List:\n"
    for emp in employees:
        text += f"- {emp}\n"
    
    await update.message.reply_text(text)

@log_command
async def fact_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    next_fact = next(facts_gen)
    await update.message.reply_text(next_fact)

@log_command
async def validate_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /validate <email>")
        return
        
    email = context.args[0]
    is_valid = validate_email(email)
    
    if is_valid:
        await update.message.reply_text(f"'{email}' is a valid email address.")
    else:
        await update.message.reply_text(f"'{email}' is an invalid email address.")

@log_command
async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    bot_admin = AdminBotUser(user_id=user.id, username=user.username or user.first_name, admin_level=5)
    
    about_text = (
        "About this Bot:\n"
        f"Authors: Group 4"
    )
    await update.message.reply_text(about_text)

@log_command
async def custom_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    employees = employee_service.get_all_employees()
    total_salary = sum([e.salary for e in employees])
    count = len(employees)
    
    stats_text = (
        "**Company Statistics**\n"
        f"Total Employees: {count}\n"
        f"Total Payroll: {total_salary} ₸\n"
    )
    if count > 0:
        avg = total_salary / count
        stats_text += f"Average Salary: {avg:.2f} ₸"
        
    await update.message.reply_text(stats_text)
