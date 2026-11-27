from fastapi import APIRouter, HTTPException, status
from app.schemas.employeeSchema import EmployeeCreate, EmployeeUpdate

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)

employees = []

employee_id = 1

@router.get('/')
def get_employee():
    return{
        "message": "Employees fetched successfully",
        "data": employees
    }

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate):
    global employee_id

    new_employee={
        "id": employee_id,
        **employee.model_dump()
    }

    employees.append(new_employee)

    employee_id += 1

    return{
        "message": "Employee Created Successfully",
        "data": new_employee
    }

@router.patch('/{employee_id}')
def update_emplyoee(employee_id: int, employee: EmployeeUpdate):
    for index, existing_employee in enumerate(employees):
        if existing_employee['id'] == employee_id:
            update_data = employee.model_dump(exclude_unset=True)
            employees[index].update(update_data)

            return{
                "message":"Employee updated successfully",
                "data": employees[index]
            }
    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )

@router.delete('/{employee_id}')
def delete_employee(employee_id: int):
    for index, employee in enumerate(employees):
        if employee['id'] == employee_id:
            deleted_emp = employees.pop(index)

            return{
                "message":"Employee deleted SuccessFully",
                "data": deleted_emp
            }
    raise HTTPException(
        status_code=404,
        detail='Employee notfound'
    )