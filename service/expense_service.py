from repository.expense_repository import ExpenseRepository
from model.expense_model import PersonalExpense
from utils.schema import ExpenseCreate, ExpenseResponse


class ExpenseService:
    def __init__(self):
        self.repository = ExpenseRepository()

    def add_expense(self, expense: ExpenseCreate):
        expense_model = PersonalExpense(
            description=expense.description,
            expense=expense.expense
        )
        self.repository.add_expense(expense_model)


    def update_expense(self, id: int, expense: ExpenseCreate):
        existing_expense = self.repository.get_expense_by_id(id)

        if existing_expense is None:
            return None

        existing_expense.description = expense.description
        existing_expense.expense = expense.expense
        self.repository.update_expense(existing_expense)


    def get_expense_by_id(self, id: int):
        expense = self.repository.get_expense_by_id(id)

        if expense is None:
            return None

        return ExpenseResponse(
            id=expense.id,
            description=expense.description,
            expense=expense.expense
        )

    def delete_expense(self, id: int):
        self.repository.delete_expense(id)

    def get_largest_expense(self):
        expense = self.repository.get_largest_expense()

        if expense is None:
            return None

        return ExpenseResponse(
            id=expense.id,
            description=expense.description,
            expense=expense.expense
        )

    def get_all_expense(self):
        expenses = self.repository.get_all_expense()

        return [
            ExpenseResponse(
                id=expense.id,
                description=expense.description,
                expense=expense.expense
            )
            for expense in expenses
        ]
    
    def get_total_expense(self):
        return self.repository.get_total_expense()