SAVE_FILE = "password_result.txt" #Save password analysis results

def save_result(result: dict) -> str:
    try:
        with open(SAVE_FILE, "a") as f:
            f.write(f"{result['timestamp']} | {result['strength_label']} | Score: {result['total_score']}\n")
            return "Result saved"
    except Exception as e:
        return f"Could not save result"

def load_results() -> list:
    lines = []
    try:
        with open(SAVE_FILE, "r") as f:
            line = f.readline()
            while line:
                lines.append(line.strip())
                line = f.readline()
    except FileNotFoundError:
        pass
    except Exception as e:
        lines.append(f"Error reading file: {e}")
    return lines
