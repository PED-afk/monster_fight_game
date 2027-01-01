

class Move():
    def __init__(self,name:str,moveType:str, accuracy:float, contactType:str, effects:list[dict],sucMessage:str, canTarget:list[bool]|dict):
        """
        name: just a str to print in menus and when used
        moveType: from Types() class
        accuracy: chance to hit target (0.0-1.0)
        contactType: from MoveContactTypes() class
        effect: list MoveEffects() class vars
        """
        
        self.__name=name
        self.__type=moveType
        self.__accuracy=accuracy
        self.__contactType=contactType
        self.__effects=effects
        self.__successMessage=sucMessage
        if isinstance(canTarget,list):
            self.__canTarget=canTarget[:4] #enemy front, back, self front, back, can target self
        elif isinstance(canTarget,dict):
            canTarget={}
            self.__canTarget=[canTarget.setdefault("enF",False),canTarget.setdefault("enB",False),canTarget.setdefault("owF",False),canTarget.setdefault("owB",False),canTarget.setdefault("self",False)]
        if not self.__canTarget[0] and not self.__canTarget[1] and not self.__canTarget[2]:
            print(f"Invalid canTarget for {self.__name}")
    
    def getName(self):
        return self.__name
    def getType(self):
        return self.__type
    def getDamage(self):
        return self.__baseDamage
    def getAcc(self):
        return self.__accuracy
    def getEffect(self):
        return self.__effects
    def getContactType(self):
        return self.__contactType
    
    def getCanTarget(self):
        return self.__canTarget
    def getCanTargetEnFront(self):
        return self.__canTarget[0]
    def getCanTargetEnBack(self):
        return self.__canTarget[1]
    def getCanTargetOwnFront(self):
        return self.__canTarget[2]
    def getCanTargetOwnBack(self):
        return self.__canTarget[3]
    def getCanTargetSelf(self):
        return self.__canTarget[4]
    
class MoveContactTypes():
    class __TargetType():
        PHYSICAL="phys"
        PSYCHIC="psy"
    class TargetingType():
        NORM_CHANCE="aim"
        EASY_CHANCE="aimed"
        HARD_CHANCE="aimless"
        IGNO_CHANCE="forced"
    PHYS_FORCE=__TargetType().PHYSICAL+TargetingType().IGNO_CHANCE
    PHYS_AIM=__TargetType().PHYSICAL+TargetingType().NORM_CHANCE
    PSY_FORCE=__TargetType().PSYCHIC+TargetingType().IGNO_CHANCE
    PSY_AIM=__TargetType().PSYCHIC+TargetingType().NORM_CHANCE
    
class MoveEffects():
    """
    """
    
    DAMAGE="dam"
    DEFFENSE="def"
    LUCK="luck"
    HEAL="heal"
    HEAL_SELF="self_heal"
    SPEED="speed"

    CONFUSED_FOR="conf"
    BURN_FOR="burn"
    POISONED_FOR="poison"
    NICE_POISONED_FOR="poison_until_1"