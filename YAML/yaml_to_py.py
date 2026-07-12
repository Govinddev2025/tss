import yaml

with open('F:/phython/YAML/yaml_data.yml','r') as file:
    data = yaml.load_all(file, Loader=yaml.FullLoader)
    for item in data:
        for key, value in item.items():
            dict = {key: value}
with open('F:/phython/YAML/from_yaml_data.py', 'w') as file:
    file.write('details = ' + str(dict))
    file.close()
