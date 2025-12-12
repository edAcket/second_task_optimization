from constraints.precedence_constraints import PrecedenceConstraints
from constraints.soft_deadline_constraints import SoftDeadlineConstraints
from linear_builder import MatrixLinearModel
from solver_adapter import SolverAdapter
from warcher import UpdateWatcher


def add_reward_objective(model: MatrixLinearModel, tasks):
    for t in tasks:
        i_y = model.get_var(f"y_{t.id}")
        model.add_objective_coef(i_y, t.reward)


def build_const(tasks, precedence, soft_deadlines):
    model = MatrixLinearModel()

    add_reward_objective(model, tasks)

    PrecedenceConstraints(precedence).add_to_model(model)
    SoftDeadlineConstraints(soft_deadlines).add_to_model(model)
    SoftDeadlineConstraints(soft_deadlines).add_objective(model)

    return model


def main_loop():
    watcher = UpdateWatcher()
    solver = (
        SolverAdapter()
    )  # Можно отнаследоваться от SolverAdapter и подставить любой солвер

    while True:
        if watcher.has_updates():
            state = watcher.fetch_state()

            model = build_const(state.tasks, state.precedence, state.soft_deadlines)

            solution = solver.solve(model)
            apply_solution(solution, model)


def apply_solution(solution, model):
    """
    Интерпретирует решение и применяет его.
    """
    pass
