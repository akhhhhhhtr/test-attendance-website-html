# Your first three changes

Leave the working roll call in place. Add one feature at a time. The three checks in [exercises.py](exercises.py) are meant to fail at the start. Each command below runs just the challenge you are working on.

## 1. Count people in the room

```sh
python -m unittest -v exercises.Here
```

Find TODO 1 in [app.py](app.py). Look at how the app calculates `marked`. Decide which two status values mean a person attended. Pass the new number to Jinja and show it in [the template](templates/index.html) near the progress counter using the format `Here: 2`.

**Try it** — Mark one Present, one Late, one Absent and one Excused. Four people are marked, two are here. Clear the Present mark. How many people are here now?

## 2. Tell the recorder when everyone has a mark

```sh
python -m unittest -v exercises.Complete
```

Find TODO 2 in the template. Use a Jinja condition to show the exact words `Roll call complete` when the roster is nonempty and every member has a mark. Look at how the heading uses the length filter.

**Try it** — Mark everyone Absent. Is the roll call finished? Clear one mark and confirm the message disappears.

## 3. Count late arrivals for one date

```sh
python -m unittest -v exercises.LateCount
```

Find TODO 3 in the open database connection. Write a small SQL query using `COUNT(*)` and a `WHERE` clause for both day and status. Bind the date with a placeholder. Use `.fetchone()` to retrieve the row and pass its number to Jinja. Display `Late: 0` when nobody is late.

**Try it** — Mark two members Late on Friday and one on Saturday. Return to Friday and correct one Late to Present. Check both days again. Add a test of your own for an empty date.

## Show your work

Run `python -m unittest -v` after every change. When done, run `python -m unittest -v test_app exercises`. The six original tests and three challenges should all pass, plus any tests you added.

If using Git, make one commit per exercise. Show your mentor a correction and explain why changing a status cannot create a second row for the same person that day.
