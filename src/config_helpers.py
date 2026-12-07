import yaml
import json

def read_yaml(path):
    with open(path, 'r') as f:
        data = yaml.load(f, Loader=yaml.SafeLoader)
        print(data)
        return data

def read_json(path):
    with open(path, 'r') as f:
        data = json.load(f)
        print(data)
        return data