

from classes.monster import Monster
from classes.item import Item

class Trainer():
    def __init__(self,name:str,team:list[Monster], money:int, items:dict[Item,int], isAITrainer:bool=True):
        self.__ISAI=isAITrainer
        self.__NAME=name
        self.team=team
        while len(self.team)!=6:
            self.team.append(None)
        self.money=money
        self.items=items
        self.activeMon=None
        self.backMon=None
    
    def getName(self):
        return self.__NAME
    def getIsAi(self):
        return self.__ISAI
    
    def AITick(self):
        if not self.getIsAi():
            return
        
    def aliveCount(self) -> dict:
        alive={}
        for i, mon in enumerate(self.team):
            if mon is not None and mon.curHp>0:
                alive[i]=1
            else:
                alive[i]=0
        return alive