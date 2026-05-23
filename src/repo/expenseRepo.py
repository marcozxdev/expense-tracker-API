from src.models.models import Expenses
from src.database.database import session


class ExpenseRepo:
    """repositorio para manejar las operaciones de gastos en la base de datos"""
    def __init__(self, session=session, model=Expenses):
        self.session = session
        self.model = model

    def get_expenses_by_user_id(self, user_id):
        """obtiene todos los gastos de un usuario por su id"""
        return self.session.query(self.model).filter_by(user_id=user_id).all()
    
    def create_expense(self, amount, description, category, date, user_id):
        """crea un nuevo registro de gasto en las base de datos"""
        expense = self.model(amount=amount, description=description, category=category, date=date, user_id=user_id)
        self.session.add(expense)
        self.session.commit()
        return expense
    
    def delete_expense(self, expense_id):
        """elimina un gasto por su id"""
        expense = self.session.query(self.model).filter_by(id=expense_id).first()
        if expense:
            self.session.delete(expense)
            self.session.commit()
            return True
        return False
    

    def update_expense(self, expense_id, amount=None, description=None, category=None, dates=None):
        """actualiza un gasto por su id con los nuevos valores proporcionados"""
        expense = self.session.query(self.model).filter_by(id=expense_id).first()
        if expense:
            if amount is not None:
                expense.amount = amount
            if description is not None:
                expense.description = description
            if category is not None:
                expense.category = category
            if dates is not None:
                expense.dates = dates
            self.session.commit()
            return expense
        return None