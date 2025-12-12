from abc import ABC, abstractmethod

from linear_builder import MatrixLinearModel


class SolverAdapter(ABC):
    """
    Интерфейс адаптера для оптимизационного солвера.
    """

    @abstractmethod
    def solve(self, model: MatrixLinearModel):
        """
        Принимает матричную линейную модель,
        возвращает решение в универсальном виде.
        """
        pass
