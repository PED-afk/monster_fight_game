

class Move():
    def __init__(self,name:str,moveType:str, accuracy:float, effect:list[dict]):
        self.__name=name
        self.__type=moveType
        self.__accuracy=accuracy
        self.__effect=effect
    
    def getName(self):
        return self.__name
    def getType(self):
        return self.__type
    def getDamage(self):
        return self.__baseDamage
    def getAcc(self):
        return self.__accuracy
    def getEffect(self):
        return self.__effect