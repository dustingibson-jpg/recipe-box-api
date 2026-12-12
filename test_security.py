from security import hash_password, verify_password

demo_password = "correct-horse-battery-staple"
stored = hash_password(demo_password)

print("hash:", stored)
print("correct:", verify_password(stored, demo_password))
print("wrong:", verify_password(stored, "bad-password"))
