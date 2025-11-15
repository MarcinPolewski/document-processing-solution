# ZPRP-Skaner-Dokumentow

## Usefull Commands 

### Run
make run-all

### Setup pre-commit hooks 
make setup 

### Remove Setup 
make unsetup

### Add normal dependency 
uv add the_name_of_dependency_same_as_with_pip

### Add dev dependency
uv add --dev name_of_dev_dependency


## References 
ADR template: https://github.com/adr/madr/blob/4.0.0/template/adr-template-minimal.md?plain=1

## Cohesive language
- get <- get single item
- list <- get multiple items 
- file <- word for file things that we collecte(image, md, .pttx, .docx )
- add <- used when adding something


## Used conventions 
- snake case 
- google doc strings
    - long: 
        ```python
        def function(arg1: int, arg2: str) -> bool:
            """Summary line.

            Extended description of the function (optional).

            Args:
                arg1 (int): Description of arg1.
                arg2 (str): Description of arg2.

            Returns:
                bool: Description of the return value.

            Raises:
                ValueError: If `arg1` is invalid.
            """
            # function body
        ```
    - short:
        ```python
            def fun() -> None:
                """Compute the factorial of a number."""
                # function body
        ```
- squash on merge
- code review on pull requests
- do not force push on main xd
- always have pre commit hooks enables
- when making an architectural decition, create an ADR(architecutral decition record)
- use cohesive language(also add to the list;) )

![alt text](image.png)


## Prezentacja co mamy
- eksperyment OCR / konwersje 
- struktura / architektura 
- ADR 
- clean architecture / DDD
- precommit hooks (mypy, ruff check, ruff format)
- apka się odpala
- funkcjonalna konwersja 