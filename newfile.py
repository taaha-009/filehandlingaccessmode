file = open("demo.txt", "r")
content = file.read()
print(content)
file.close()

file = open("demo.txt", "w")
file.write("Hello my name is Taaha. I'm a grade 10 student.")
file.close()

file = open("demo.txt", "a")
file.write("\nI like playing Minecraft")
file.close()