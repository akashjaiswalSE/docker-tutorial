with open("names.txt", "r") as f:
    names = f.readlines()

for name in names:
    print(f"Hello {name.strip()} from Docker in Python, let's learn Docker together!")


