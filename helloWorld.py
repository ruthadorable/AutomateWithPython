print("Hello World")
text=input("How are you? \n")
print(text)
todos= []
num='c'
question="Enter a todo or 'q' to exit"
user_prompt=input(question)
while user_prompt != 'q' :

    todos.append(user_prompt)
    user_prompt=input(question)
    user_prompt=user_prompt.lower()
if(len(todos)==0):
    print("Relax! you have nothing to do")
else:
    print("today you have "+str(len(todos))+" todos")

print(todos)
print(type(num))
def greet(name):
    return f"Hello ,{name}!"
name=input("what's your name?")
print(greet(name))