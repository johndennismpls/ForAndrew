import random

print("Hello Andrew!")

totalCorrect = 0
inARow = 0

x = random.randint(1, 10)
y = random.randint(1, 10)


while True:
  print(x, " + " , y , " = ");
  myInput = 0
  try:
    myInput = int(input())
  except ValueError:
    continue 
  expected = x + y
  if(myInput == expected):
    x = random.randint(1, 10)
    y = random.randint(1, 10)
    totalCorrect += 1
    inARow += 1
    print("you did it\n", "in a row: ", inARow, "\n", "total Correct:", totalCorrect, "\n")
  else:
    print("oops")
    inARow = 0
