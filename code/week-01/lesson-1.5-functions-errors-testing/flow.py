def attempt(value: str) -> None:
    print(f"attempt({value!r})")
    try:
        number = int(value)
    except ValueError as exc:
        print("  except :", exc)
    else:
        print("  else   : parsed", number)
    finally:
        print("  finally: always runs")


attempt("42")
attempt("forty-two")
print([cls.__name__ for cls in ZeroDivisionError.__mro__])
print([cls.__name__ for cls in KeyboardInterrupt.__mro__])
