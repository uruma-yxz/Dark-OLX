from abc import ABC , abstractmethod

from Model.ConsultaModel import ConsultaModel
from Model.ProductModel import ProductModel

class IBot(ABC):
    @classmethod
    @abstractmethod
    def exe(cul:ConsultaModel) -> ProductModel:
        return'obrigatorio'