from src.models.models import Users
from src.database.database import session




class UserRepo:
    def __init__(self, session=session, model=Users):
        self.session = session
        self.model = model

    def create_user(self, name, email, password):
        """crea un nuevo usario en la base de datos"""
        user = self.model(name=name, email=email, password=password)
        self.session.add(user)
        self.session.commit()
        return user
    

    def get_user_by_email(self, email):
        """obtiene un usario por su email"""
        user = self.session.query(self.model).filter_by(email=email).first()
        return user 
    


    