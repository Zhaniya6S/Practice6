with open("demofile.txt", "a") as f:
  f.write("Now the file has more content!")

with open("demofile.txt") as f:
  print(f.read())