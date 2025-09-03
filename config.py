#Script intended to provide a simple configuration of the json files in case that is too complex
from json import dumps


server_ip = input("Server ip: ")
server_port = int(input("Server port: "))

new_config = {"ip": server_ip, "port": server_port}

#opens file and writes to it in json format
def configure(path):
    with open(path, "w") as file:
        file.write(dumps(new_config))


#calls the function for every needed path
configure("./utilities/config.json")
