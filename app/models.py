from sqlalchemy import Column, Integer, String, Float, Date
from .database import Base

class Medicamento(Base):
    __tablename__ = "medicamentos"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    preco = Column(Float)
    quantidade = Column(Integer)
    validade = Column(Date)