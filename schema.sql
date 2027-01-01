CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL CHECK (length(trim(name)) > 0)
);

-- A missing row means "unmarked". Absence is an explicit decision.
CREATE TABLE IF NOT EXISTS marks (
    member_id INTEGER NOT NULL REFERENCES members(id),
    day TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('Present', 'Late', 'Absent', 'Excused')),
    PRIMARY KEY (member_id, day)
);

-- Fictional practice roster. Keep each ID attached to the same person.
INSERT INTO members (id, name) VALUES
    (101, 'Alya Putri'),
    (102, 'Bima Arya'),
    (103, 'Citra Dewi'),
    (104, 'Dimas Adi'),
    (105, 'Laras Ayu'),
    (106, 'Nara Putra')
ON CONFLICT(id) DO NOTHING;
