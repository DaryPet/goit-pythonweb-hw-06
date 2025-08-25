# run poetry
`poetry env activate`

`docker run --name hw06-postgres -p 5432:5432 -e POSTGRES_PASSWORD=supersecret -d postgres`

# run migrations
`alembic init alembic`
`alembic revision --autogenerate -m "init schema"`
# apply migrations
`alembic upgrade head`
# run seed
`poetry run python seeds/seed.py`
# run main
`poetry run python main.py select1`
`poetry run python main.py select2 --subject_id 1`
`poetry run python main.py select3 --subject_id 1`
`poetry run python main.py select4`
`poetry run python main.py select5 --teacher_id 1`
`poetry run python main.py select6 --group_id 1`
`poetry run python main.py select7 --group_id 1 --subject_id 1`
`poetry run python main.py select8 --teacher_id 1`
`poetry run python main.py select9 --student_id 1`
`poetry run python main.py select10 --student_id 1 --teacher_id 1`

# run black
`poetry run black .`