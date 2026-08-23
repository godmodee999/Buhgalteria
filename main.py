from application.salary import calculate_salary
from application.db.people import get_employees
import datetime
now = datetime.datetime.now()
if __name__ == '__main__':
    get_employees()
    print(now)
    calculate_salary()
    print(now)
