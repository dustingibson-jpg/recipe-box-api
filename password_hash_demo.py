from werkzeug.security import generate_password_hash, check_password_hash

password = "correct-horse-battery-staple"  # demo password ONLY
stored_hash = generate_password_hash(password)

print("Stored hash:", stored_hash)
print("Correct candidate:", check_password_hash(stored_hash, "correct-horse-battery-staple"))
print("Wrong candidate:", check_password_hash(stored_hash, "totally-wrong-password"))
