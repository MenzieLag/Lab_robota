users = {
    232: "Alice",
    550: "Bob",
    190: "Jack"
}

for _ in range(4):
    user_id = int(input())
    name = users.get(user_id, "to all")
    print(f"Hi, {name}!")
