# Unit Static Analyser Molecular Dynamics Demo Project

This project is a simple exemplar demonstration of usage of the [unit-static-analyser]
in a scientific code base.

## Running Unit Static Analysis

It is recommended you create and activate a standalone virtual environment then run:

```bash
pip install -r requirements.txt
unit-static-analyser ./moldyn
```

This should simply show no errors were detected. To see the units discovered within the
code base you can run:

```bash
unit-static-analyser -u ./moldyn
```

## How it Works

Units are declared in the codebase via type aliases in `moldyn/unit_types.py`.
These are imported in `moldyn/md_engine.py` and applied as typical type hints. Running
`unit-static-analyser` tracks the units associated with different variables and checks
for correct usage. For more detail see [unit-static-analyser].

To experiment, try changing some of the unit strings defined in `unit_types.py` and see
the errors generated when the tool is run.

[unit-static-analyser]: https://github.com/cc-a/unit_static_analyser
