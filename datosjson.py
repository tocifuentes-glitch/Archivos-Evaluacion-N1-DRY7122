import json

with open('myfile.json', 'r') as json_file:
    ourjson = json.load(json_file)

print("Valor del token:", ourjson.get('access_token'))
print("Tiempo antes de que caduque:", ourjson.get('expires_in'))
