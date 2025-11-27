# Virtual enviroments help us to isolate python enviroments 
# To activate virtual enviroment use commnad -->  my_env\Scripts\activate
# To deactivate virtual enviroment use commnad --> deactivate


#-------------------Commands for pip---------------------------------#
# pip list
# pip install --upgrade pip
# pip install <package_name>
# pip install <package_name>==<version>
# pip uninstall <package_name>
# pip freeze > requirements.txt --> Command to generate requirements.txt file 
# pip install -r requirements.txt
# pip show <package_name>
# pip list --outdated
# pip list --outdated --format=freeze | grep -v '^\-e' | cut -d = -f 1  | xargs -n1 pip install -U
#-------------------Commands for pip---------------------------------#

import moviepy