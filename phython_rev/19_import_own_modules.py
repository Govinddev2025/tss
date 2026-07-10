#import own modules

import module_example as me

ad = me.mathf(10, 5)
print(ad.add())
print(ad.subtract())
print(ad.multiply())
print(ad.divide())

# import class_example as ce

from module_example import mathf as mf

mf = mf(10, 5)
print(mf.add())
print(mf.subtract())
print(mf.multiply())
print(mf.divide())

# if we dont have class in module_example.py then we can import the function directly

# (like this ) from module_example import add, subtract, multiply, divide

# from another path/directory we can import the module by adding the path to sys.path

#from sys import path

#path.append('/path/to/your/module')

#from another folder/directory within same project we can import the module

#from day1.module_example import mathf as mf2
