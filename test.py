import os

path = '/Volumes/College/Projects/DrSo.rt/Testing_Zone/bruhpyyyyyyyy'
fileName = os.path.splitext(path)[0].upper()
extension = os.path.splitext(path)[1].lower()
print(fileName)
print(extension)