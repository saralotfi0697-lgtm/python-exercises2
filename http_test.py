import requests

r = requests.get('https://jsonplaceholder.typicode.com/todos')
print(r.status_code)
print(r.json())
data=r.json()
'''print(data['title'])
print(data['completed'])'''
print(len(data))
for i in (data[:5]):
    print(i['title'])
