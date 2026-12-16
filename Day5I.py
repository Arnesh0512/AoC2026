def multiply(String, num):
    return str(int(String)*num)

def divide(String, num):
    return str(int(String)//num)
    
def octal(String):
    return str(oct(int(String))[2:])

def backspace(String):
    output = String[0:-1]
    if output == "":
        return "0"
    else:
        return output
        

def append(String, num):
    if String == "0":
        return str(num)
    return String+str(num)
 


def replace(String, old, new):
    return String.replace(str(old),str(new))

def nigga(String):
    return String
    
    
list = [(divide, ["",2]), (replace, ["",0,1]), (replace, ["",1,9]), (backspace,[""]), (multiply, ["",5]), (append, ["",2]), (append, ["",9]), (multiply, ["",8]), (octal, [""]), (nigga, [""])]

#list = [(append, ["",9]), (multiply, ["",9]), (divide,["",2]), (replace,["",1,9]), (octal,[""]), (backspace, [""]), (nigga, [""])]

answer = set()
for i in range(len(list)):
    for j in range(len(list)):
        for k in range(len(list)):
            String = "0"
            args = list[i][1]
            args[0] = String
            String = list[i][0](*args)
            args = list[j][1]
            args[0] = String
            String = list[j][0](*args)
            args = list[k][1]
            args[0] = String
            String = list[k][0](*args)
            
            answer.add(String)

print(sum([int(i) for i in answer]))
