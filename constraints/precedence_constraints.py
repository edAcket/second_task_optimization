from linear_builder import MatrixLinearModel


class PrecedenceConstraints:
    def __init__(self, precedence_list):
        self.precedence_list = precedence_list

    def add_to_model(self, model: MatrixLinearModel):
        for c in self.precedence_list:
            i_after = model.get_var(f"S_{c.after}")
            i_before = model.get_var(f"S_{c.before}")

            row = {
                i_after: 1.0,
                i_before: -1.0,
            }

            model.add_constraint(coeffs=row, sense=">=", rhs=c.duration_before)
