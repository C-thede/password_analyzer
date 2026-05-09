def validate_password(password) -> tuple:
    try:
        if not isinstance(password, str):
            raise TypeError("Input must be a string")
        elif len(password) == 0:
            return (False, "Password cannot be empty")
        elif password.isspace():
            return (False, "Password cannot include spaces")
        elif len(password) > 128:
            return (False, "Password too long")
        else:
            return (True, "OK")
        
    except TypeError as e:
        return (False, str(e))
    except Exception as e:
        return (False, f"Unexptected error: {e}")
