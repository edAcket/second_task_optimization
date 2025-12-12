from linear_builder import MatrixLinearModel


class SoftDeadlineConstraints:
    def __init__(self, soft_deadlines):
        self.soft_deadlines = soft_deadlines

    def add_to_model(self, model: MatrixLinearModel):
        for c in self.soft_deadlines:
            i_penalty = model.get_var(f"penalty_{c.task_id}")
            i_start = model.get_var(f"S_{c.task_id}")

            # Основное ограничение
            row_main = {
                i_penalty: 1.0,
                i_start: -c.penalty_per_unit,
            }

            rhs_main = c.penalty_per_unit * (c.duration - c.deadline)

            model.add_constraint(coeffs=row_main, sense=">=", rhs=rhs_main)

            # Ограничение сверху
            row_cap = {
                i_penalty: 1.0,
            }

            model.add_constraint(coeffs=row_cap, sense="<=", rhs=c.max_penalty)

    def add_objective(self, model: MatrixLinearModel):
        for c in self.soft_deadlines:
            i_penalty = model.get_var(f"penalty_{c.task_id}")
            model.add_objective_coef(i_penalty, -1.0)
