import yaml

details = [{
    "name": "raj",
    "age": 25,
    "occupation": "engineer",
    "address": {
        "street": "123 Main St",
        "city": "Anytown",
        "state": "CA",
        "zip": 12345
        }
    },
    {
    "name": "sita",
        "age": 30,
        "occupation": "doctor",
        "address": {
            "street": "456 Elm St",
            "city": "Othertown",
            "state": "NY",
            "zip": 67890
    }
}]

#dump the details dictionary to a YAML file
print(yaml.dump(details))

with open("py_data.yml", "w") as file:
    yaml.dump(details, file)
    file.close()
