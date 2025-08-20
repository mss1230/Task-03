import re

def password_strength(password):
    strength_points = 0
    feedback = []

    # Criteria checks
    if len(password) >= 8:
        strength_points += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        strength_points += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        strength_points += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        strength_points += 1
    else:
        feedback.append("Add at least one number.")

    if re.search(r"[@$!%*?&^#_+=-]", password):
        strength_points += 1
    else:
        feedback.append("Add at least one special character (e.g. @, #, $, %, &).")

    # Strength assessment
    if strength_points == 5:
        strength = "Strong"
    elif strength_points >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, feedback


# Example usage
if __name__ == "__main__":
    user_password = input("Enter your password: ")
    strength, feedback = password_strength(user_password)

    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("Suggestions to improve your password:")
        for f in feedback:
            print(f"- {f}")
