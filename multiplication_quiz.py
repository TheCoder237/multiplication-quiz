print("!MULTIPLICATION QUIZ!")
print("----------------------\n")

while True:
  try:
    multiply = int(input("Multiples of: "))
    if multiply > 0:
      break
    print("please enter a positive number")
  except ValueError:
    print("please enter a whole number")

  
end = (multiply * 10)+multiply
counter = 0
score = 0

for answer in range (multiply, end, multiply):
  counter += 1
  ans = int(input(f"{counter} x {multiply} = " ))
  
  if ans == answer:
    score += 1
    print ("Correct!\n")
  else:
    print(f"Incorrect\nAnswer: {answer}\n")

print("-" * 30)
print(f"Score: {score} out of 10")

if (score == 10 ):
  print("🥳🤓😝 [Congratulations Nerd lol]")
elif score >= 8:
  print("🤓🤓🤓 [Great Job]")
elif score >= 5:
  print("🧐😭👍 [Keep Practicing]")
else:
  print("😬🫵📚 [Don't Give Up. I believe in you]")

