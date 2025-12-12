PRAGMA foreign_keys = ON;

-- -------------------------
-- Задачи
-- -------------------------
CREATE TABLE tasks (
    task_id     INTEGER PRIMARY KEY,
    duration    INTEGER NOT NULL CHECK (duration > 0),
    deadline    INTEGER NOT NULL CHECK (deadline >= 0),
    reward      INTEGER NOT NULL CHECK (reward >= 0)
);

-- -------------------------
-- Precedence: i строго после j
-- -------------------------
CREATE TABLE precedence_constraints (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    before_task_id  INTEGER NOT NULL,
    after_task_id   INTEGER NOT NULL,

    FOREIGN KEY (before_task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (after_task_id)  REFERENCES tasks(task_id),
    CHECK (before_task_id <> after_task_id)
);

-- -------------------------
-- Soft deadline со штрафом
-- -------------------------
CREATE TABLE soft_deadline_constraints (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id           INTEGER NOT NULL,
    penalty_per_unit  INTEGER NOT NULL CHECK (penalty_per_unit > 0),
    max_penalty       INTEGER NOT NULL CHECK (max_penalty >= 0),

    FOREIGN KEY (task_id) REFERENCES tasks(task_id)
);
