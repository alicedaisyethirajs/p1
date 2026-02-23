from setuptools import find_packages,setup
from typing import List


HYPHEN_E_DOT = "-e ."

def get_req(file_path : str)->List:
    """returns a list of requirements"""

    req = []
    with open(file_path) as file_obj:
        req = file_obj.readlines()
        req = [r.replace("\n","") for r in req]
    


        if HYPHEN_E_DOT in req:
            req.remove(HYPHEN_E_DOT)
    


    return req




setup(
    name = "mlproject",
    version = "0.0.1",
    packages = find_packages(),
    install_req = get_req("req.txt")
)

