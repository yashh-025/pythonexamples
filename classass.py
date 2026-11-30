f = open("data.txt","r")
content = f.read()
count=0
print("content of file=\n" , content)
for ch in content:
    if ch.lower() in "aeiou":
        count += 1
print("\ntotal vowels:",count)


# lines = f.readlines()
# print("Total lines:", len(lines))
