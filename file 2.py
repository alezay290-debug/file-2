raw=" ali khan , cs-2024 , 3.456 "
parts=raw.split(",")
name=parts[0].strip().title()
roll=parts[1].strip().upper()
gpa=float(parts[2].strip())
print(f"{roll} | {name} | gpa: {gpa:.2f}")
