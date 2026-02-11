from functions.write_file import write_file

def t(u,v,w):
    print(write_file(u,v,w))

t("calculator","lorem.txt","wait, this isn't lorem ipsum")
t("calculator","pkg/morelorem.txt","lorem ipsum dolor sit amet")
t("calculator","/tmp/temp.txt","this should not be allowed")
