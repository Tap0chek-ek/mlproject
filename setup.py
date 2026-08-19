#Machine Learning package
from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT='-e .'
def get_requirements(file_path:str)->List[str]:
    '''
    this function will return the list of requirements
    '''
    requirements = []
    with open(file_path) as file_obj: 
        requirenemts=file_obj.readlines()
        requirements=[req.replace("\n", "")for req in requirements]
        if HYPEN_E_DOT in requirenemts:
            requirenemts.remove(HYPEN_E_DOT)
    return requirenemts

setup(
    name='mlproject',
    version='0.0.1',
    author='Daria',
    author_email='07octoberd@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')

)