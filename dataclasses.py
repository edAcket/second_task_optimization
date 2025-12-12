from dataclasses import dataclass


@dataclass
class Task:
    id: int
    duration: int
    deadline: int
    reward: int


@dataclass
class PrecedenceConstraint:
    before: int
    after: int


@dataclass
class SoftDeadlineConstraint:
    task_id: int
    penalty_per_unit: int
    max_penalty: int
