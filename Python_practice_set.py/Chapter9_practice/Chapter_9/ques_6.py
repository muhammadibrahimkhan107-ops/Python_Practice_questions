with open("log.txt" , "r") as f:
    content = f.read()

if ("python" in content):
    print("Yes python is in the file")

else:
    print("python is not present in the file")
