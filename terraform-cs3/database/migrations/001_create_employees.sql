CREATE TABLE employees (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL,
    email text NOT NULL UNIQUE,
    department text NOT NULL,
    status text NOT NULL CHECK (status IN ('pending', 'active', 'offboarded')),
    role text NOT NULL
);