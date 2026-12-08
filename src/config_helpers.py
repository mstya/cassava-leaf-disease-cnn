import yaml
import json

def read_yaml(path):
    with open(path, 'r') as f:
        data = yaml.load(f, Loader=yaml.SafeLoader)
        return data

def read_json(path):
    with open(path, 'r') as f:
        data = json.load(f)
        return data