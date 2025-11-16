CREATE TABLE IF NOT EXISTS sales (
  id serial PRIMARY KEY,
  date date,
  region varchar,
  product varchar,
  units_sold integer,
  unit_price numeric,
  revenue numeric,
  cost numeric,
  profit numeric
);
