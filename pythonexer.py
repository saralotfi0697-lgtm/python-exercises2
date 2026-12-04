"""class Task:
    def __init__(self,title,is_done=False):
        self.title=title
        self.is_done=is_done
    @classmethod
    def from_string(cls,text):
        title,is_done=text.split(',')
        return cls(title.strip(),is_done.strip()=='True')
    def show(self):
        return(f'Title:{self.title}\nIs_done:{self.is_done}')
t=Task.from_string('buy milk , True')
print(t.show())"""

with open('notes.txt','w')as f:
    f.writelines(['Sara\n','Reza\n','Amir\n'])
with open('notes.txt','r')as f:
    read=f.read()
print(read)
with open('notes.txt','a')as f:
    f.write('Zahra\n')
with open('notes.txt','r')as f:
    for i in f:
        print(i.strip())
with open('notes.txt','r')as f:
    read=f.readlines()  
    names=[]
    for i in read:
        names.append(i.strip('\n'))

print(names)
print(len(names))