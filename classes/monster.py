
from classes.move import Move

class Monster():
    def __init__(self,name:str,maxHP:int,normDam:int,normDef:int,specDam:int,specDef:int,speed:int,monType:list[str],moves:list[Move],canLearn:dict):
        """
        following should be between 0 and 100
        normDam, normDef, specDam, specDef, speed
        """
        
        self.__name=name
        self.__TYPE=[monType] if isinstance(monType, str) else monType
        self.__maxHp=maxHP
        self.curHp=self.__maxHp
        self.__normalDamage=normDam
        self.__normalDefense=normDef
        self.__specialDamage=specDam
        self.__specialDefense=specDef
        self.__speed=speed
        self.statuses=[]
        self.moves=moves
        self.__level=0
        self.xp=0
        self.__canLearn=canLearn

    def getMaxHp(self):
        return self.__maxHp
    def getNormDam(self):
        return self.__normalDamage
    def getSpecDam(self):
        return self.__specialDamage
    def getNormDef(self):
        return self.__normalDefense
    def getSpecDef(self):
        return self.__specialDefense
    def getSpeed(self):
        return self.__speed
    def getLevel(self):
        return self.__level
    def getType(self) -> list:
        return self.__TYPE
    def getName(self):
        return self.__name
    
    def turnPassed(self):
        #to update status effects and shi
        pass