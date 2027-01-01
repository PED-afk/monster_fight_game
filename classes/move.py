

class Move():
    def __init__(self, name:str, moveType:str, accuracy:float, hitMessage:str, contactType:str, damage:int, appliedEffects:list[dict], canTarget:list[bool]|dict, desc:str):
        """
        name: just a str to print in menus and when used
        moveType: from Types() class
        accuracy: chance to hit target (0.0-1.0)
        contactType: from MoveContactTypes() class
        effect: from MoveEffects()
        """
        
        self.__name=name
        self.__type=moveType
        self.__accuracy=accuracy
        self.__contType=contactType
        self.__dmg=damage
        self.__effects=appliedEffects
        self.__hitMes=hitMessage
        if isinstance(canTarget,list):
            while len(canTarget)<4:
                canTarget.append(False)
            self.__canTarget=canTarget[:4] #enemy front, back, self front, back, can target self
        elif isinstance(canTarget,dict):
            canTarget={}
            self.__canTarget=[canTarget.setdefault("enF",False),canTarget.setdefault("enB",False),canTarget.setdefault("owF",False),canTarget.setdefault("owB",False),canTarget.setdefault("self",False)]
        if not self.__canTarget[0] and not self.__canTarget[1] and not self.__canTarget[2] and not self.__canTarget[4]: #any enemy, own front, self
            print(f"Invalid canTarget for '{self.__name}'")
        self.__desc=desc
    
    def getName(self):
        return self.__name
    def getDesc(self):
        return self.__desc
    def getType(self):
        return self.__type
    def getDamage(self):
        return self.__dmg
    def getAcc(self):
        return self.__accuracy
    def getEffect(self):
        return self.__effects
    def getContactType(self):
        return self.__contType
    def getMessage(self):
        return self.__hitMes
    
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
        SPED_CHANCE="speed_maters" #if attacker speed bigger hits otherwise try
    PHYS_FORCE=__TargetType().PHYSICAL+TargetingType().IGNO_CHANCE
    PHYS_AIM=__TargetType().PHYSICAL+TargetingType().NORM_CHANCE
    PHYS_AIM_SPEED=__TargetType().PHYSICAL+TargetingType().SPED_CHANCE
    
    PSY_FORCE=__TargetType().PSYCHIC+TargetingType().IGNO_CHANCE
    PSY_AIM=__TargetType().PSYCHIC+TargetingType().NORM_CHANCE
    
class MoveEffects():
    """
    """
    DAMAGE="dmg"
    DEFENSE="def"
    LUCK="luck"
    HEAL_SELF="self_heal"
    SPEED="speed"

    CONFUSED="conf"
    BURN="burn"
    POISONED="poison"
    NICE_POISONED="poison_until_1"
    WET="wet"