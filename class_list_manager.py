# Class List Manager - Group 3
# MIS 211 Bonus Assignment (GitHub Teamwork)
names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]
# ===== Each student adds her function BELOW this line =====

# Written by: Rand (task 2)
def search_name(names, name):
    for student in names:
        if student.lower() == name.lower():
            return True
    return False
#Written by: Retaj (task 8)
def remove_duplicates(names):
    unique_names = []
    for name in names:
        if name not in unique_names:
            unique_names.append(name)
    return unique_names
    
# Written by: Leena (task 5)
def names_starting_with(names, letter):
    matching_names = []
    for name in names:
        if name.startswith(letter):
            matching_names.append(name)
    return matching_names
    
#written by: Jori (task 4)
def to_upper(names):
    upper_names = []
    for name in names:
        upper_names.append(name.upper())
    return upper_names

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Is Noura in the list?", search_name(names, "Noura"))
    print("Unique names:", remove_duplicates(names))
    print("Uppercase names:", to_upper(names))
    print("Names starting with L:", names_starting_with(names, "L"))

main()
