class MatrixLinearModel:
    """
    Хранит линейную модель в матричном виде:
        max c^T x
        A x (<=, =, >=) b
    """

    def __init__(self):
        # Индексация переменных
        self.var_index = {}  # name -> index
        self.next_var = 0

        # Ограничения
        self.A = []  # list[dict[int, float]]
        self.sense = []  # "<=", ">=", "="
        self.b = []  # list[float]

        # Целевая функция
        self.c = {}  # index -> coefficient

    def get_var(self, name: str) -> int:
        """
        Возвращает индекс переменной, создавая её при необходимости.
        """
        if name not in self.var_index:
            self.var_index[name] = self.next_var
            self.next_var += 1
        return self.var_index[name]

    def add_constraint(self, coeffs: dict, sense: str, rhs: float):
        """
        Добавляет строку матрицы A.
        coeffs: {var_index: coefficient}
        sense: "<=", ">=", "="
        rhs: правая часть
        """
        self.A.append(coeffs)
        self.sense.append(sense)
        self.b.append(rhs)

    def add_objective_coef(self, var_idx: int, coef: float):
        """
        Добавляет коэффициент в целевую функцию.
        """
        self.c[var_idx] = self.c.get(var_idx, 0.0) + coef
