from datetime import datetime


class PasswordChecker: # Class that stores the raw password
    
    def __init__(self, password: str):
        self.password = password #Constructor storing password as an instance

class PasswordAnalyzer(PasswordChecker):
    """
    Class inherits from PasswordChecker
    to perform a strength analysis on the user input
    """
    WEAK_PATTERNS: tuple = (
        "password", "admin", "12345678", "letmein", "abc12345",
        "qwerty", "password123", "Aa123456", "Pass@123", "11111",
        "P@ssw0rd", "admintelecom", "Admin@123", "112233", "dragon",
        "baseball", "welcome", "princess", "123qwe", "sunshine"
    )

    def __init__(self, password: str):
        super().__init__(password) # call PasswordChecker class constructor
        
        # Dictionary that holds analysis results
        self.results: dict = {
            "password": self.password,
            "timestamp": None,
            "length_score": 0,
            "variety_score": 0,
            "pattern_penalty": 0,
            "total_score": 0,
            "strength_label": "",
            "details": [],
            "suggestions": []
        }

    def check_length(self) -> int:
        length = len(self.password)
        score = 0        
        msg = ""    

        if length < 6:
            score, msg = 0, "Too short — aim for at least 8 characters"
        elif length < 8:
            score, msg = 10, "Short — try to reach 12+ characters"
        elif length < 12:
            score, msg = 20, "Acceptable length"
        else:
            score, msg = 30, "Good length"

        self.results["details"].append(msg)
        return score
    
    def check_character(self) -> int:
        """
        Rewards the user points for using differnet characters
        using a for loop and SET for the character categories 
        """

        # Tracks characters
        found_category: set = set()

        # For loop
        for char in self.password:
            if char.isupper():
                found_category.add("uppercase")
            elif char.islower():
                found_category.add("lowercase")
            elif char.isdigit():
                found_category.add("digit")
            else:
                found_category.add("special")

        score = len(found_category) * 10 # for 10 points per categorie

        # message for each category
        category_labels = {
            "uppercase": "Contains uppercase",
            "lowercase": "Contains lowercase",
            "digit": "Contains numbers",
            "special": "Contains special characters"
        }
        missing_labels = {
            "uppercase": "Add uppercase letters",
            "lowercase": "Add lowercase letters",
            "digit": "Add numbers (0-9)",
            "special": "Add special characters (!, @, #, $, ...)"
        }

        for category, label in category_labels.items():
            if category in found_category:
                self.results["details"].append(label)
            else:
                self.results["suggestions"].append(missing_labels[category])

        return score
    
    def check_common_patterns(self) -> int:
        """
        Docks 30 points from the user if their password matches a 
        weak pattern from WEAK_PATTERNS
        """
        lower_password = self.password.lower()

        for pattern in self.WEAK_PATTERNS:
            if pattern in lower_password:
                self.results["details"].append(
                    f"Matches common weak password: '{pattern}'"
                )
                self.results["suggestions"].append(
                    "Avoid common words or patterns"
                )
                return 30
            
        self.results["details"].append("No common weak patterns detected")
        return 0
        
    def get_timestamp(self) -> str: # Returns the date/time as a string
            now = datetime.now()
            timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
            self.results["timestamp"] = timestamp
            return timestamp
        
    def calculate_score(self) -> int: # Combine scores into final score (0-100)
        raw_score = (
            self.results["length_score"]
            + self.results["variety_score"]
            - self.results["pattern_penalty"]
        )
        total = max(0, min(100, raw_score))
        self.results["total_score"] = total

        if total < 20:
            label = "Very weak"
        elif total < 40:
            label = "Weak"
        elif total < 60:
            label = "Fair"
        elif total < 80:
            label = "Strong"
        else:
            label = "Very strong"

        self.results["strength_label"] = label
        return total
        
    def check(self) -> dict:
        self.results["details"] = [] #reset result list
        self.results["suggestions"] = [] 
        self.results["length_score"] = self.check_length()
        self.results["variety_score"] = self.check_character()
        self.results["pattern_penalty"] = self.check_common_patterns()

        # Calculate the final score
        self.calculate_score() 

        # Record timestamp
        self.get_timestamp()
        return self.results

    def get_feedback(self) -> str:
        r = self.results
        line = [
            f"Password : {'*' * len(self.password)}",
            f"Analyzed : {r['timestamp']}",
            f"Score : {r['total_score']} / 100",
            f"Strength : {r['strength_label']}",
            "",
            "--- Details ---",
            ]
        for item in r["details"]:
            line.append(f"-{item}")
            
            if r["suggestions"]:
                line.append("")
                line.append("--- Suggestions ---")
                for tip in r["suggestions"]:
                    line.append(f"- {tip}")
            return "\n".join(line)