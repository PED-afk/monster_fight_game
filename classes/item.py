
BALL_ITEMS_NAME="Cap"

class Item():
    def __init__(self,name:str,cost:int,effect:dict):
        self.__name=name
        self.__cost=cost
        self.__effect=effect
        
    def getName(self):
        return self.__name
    def getCost(self):
        return self.__cost
    def getEffect(self):
        return self.__effect