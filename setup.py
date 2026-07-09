from setuptools import setup, find_packages
from typing import List


HYPHEN_DOT_E = '-e .'
def get_reqiurement(file_path: str) -> List[str]:
    '''This function is going to return list of requirement'''
    requirements = []
    with open(file_path) as f:
        requirements = f.read().splitlines()
    if HYPHEN_DOT_E in requirements:
        requirements.remove(HYPHEN_DOT_E)
    return requirements

setup(
    name="ml_project",
    version="0.1.0",
    packages=find_packages(),
    author="akash",
    author_email="akashpradhan8336@gmail.com",
    install_requires=get_reqiurement('requirements.txt')
)
