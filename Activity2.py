a={"Red","Blue","pink","White","Black"}
b={"orange","Blue","pink","White","Purple"}

print("Common colours:")
print(a.intersection(b),"\n")
print("All unique colours:")
print(a.union(b),"\n")

print("difference:a colours only except common colours:")
print(a.difference(b),"\n")

print("difference:b colours only except common colours:")
print(b.difference(a),"\n")

print("symmetric difference:All colours except the common colours:")
print(a.symmetric_difference(b))