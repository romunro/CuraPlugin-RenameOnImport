from . import RenameOnImport

def getMetaData():
    return {}

def register(app):
    # Returning a dictionary with "extension" is the most compatible way
    return {"extension": RenameOnImport.RenameOnImport()}