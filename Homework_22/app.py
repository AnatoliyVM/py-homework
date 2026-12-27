def Add_new_line(clean_line, prefix=""):
    new_line = prefix
    for char in clean_line:
        if len(new_line) < 80 or char != " ":
            new_line += char
        else:
            text.write(new_line + "\n")
            new_line = ""
    return new_line


file = open("captions.sbv", encoding="UTF-8")
text = open("new_text.txt", "w", encoding="UTF-8")

 
new_line = "\t" # первая строка с отступом

for line in file:

    if not line.strip():
            continue

    # чтобы 100%  убрать только время а не случайные строки где погут быть ":"        
    if len(line) > 8  and line[1] == ":" and line[4] == ":" or line[0] == "[":
        continue

    if new_line and not new_line.endswith(" "):
            new_line += " "

    new_line = Add_new_line(line.strip(), new_line) 

if new_line.strip():
    text.write(new_line.rstrip() + "\n")             

text.close()
file.close()