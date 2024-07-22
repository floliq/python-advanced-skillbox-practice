import yaml
import configparser
import logging.config

config_object = configparser.ConfigParser(interpolation=None)
config_object.read("logging_conf.ini")

output_dict = config_object._sections

print(output_dict)

with open("logging_conf.yaml", "w") as yaml_file:
    yaml.safe_dump(output_dict, yaml_file, sort_keys=False)

with open("logging_conf.yaml") as stream:
    config = yaml.load(stream, Loader=yaml.FullLoader)





