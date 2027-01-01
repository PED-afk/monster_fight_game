import math
from data.types import Types

class Mul():
    IMMU=0.0
    INEF=0.25
    WEAK=0.5
    NORM=1.0
    EFFC=1.5
    SUPE=2.0
    CRIT=2.5
    INST=math.inf
    
MULT_STR={
    Mul.IMMU:"No Effect",
    Mul.INEF:"Was Almost Useless",
    Mul.WEAK:"Not Very Effective",
    Mul.NORM:"",
    Mul.EFFC:"Hit Harder Than Expected",
    Mul.SUPE:"Super Effective",
    Mul.CRIT:"Devastating",
    Mul.INST:"Obliterated"
}


class Weakness():
    #atk\rec  NORMAL,  WATER,   FIRE,    EARTH,   PLANT,   WIND,    ELECTRIC,ICE,     GHOST,   DARKNESS,METAL,   LIGHT
    NORMAL  =[Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM]
    WATER   =[Mul.NORM,Mul.NORM,Mul.SUPE,Mul.SUPE,Mul.WEAK,Mul.WEAK,Mul.IMMU,Mul.WEAK,Mul.CRIT,Mul.SUPE,Mul.SUPE,Mul.EFFC]
    FIRE    =[Mul.NORM,Mul.WEAK,Mul.NORM,Mul.IMMU,Mul.CRIT,Mul.CRIT,Mul.NORM,Mul.EFFC,Mul.NORM,Mul.INST,Mul.SUPE,Mul.NORM]
    EARTH   =[Mul.NORM,Mul.WEAK,Mul.CRIT,Mul.NORM,Mul.WEAK,Mul.SUPE,Mul.CRIT,Mul.SUPE,Mul.IMMU,Mul.IMMU,Mul.NORM,Mul.NORM]
    PLANT   =[Mul.NORM,Mul.EFFC,Mul.IMMU,Mul.EFFC,Mul.NORM,Mul.WEAK,Mul.NORM,Mul.WEAK,Mul.NORM,Mul.IMMU,Mul.WEAK,Mul.SUPE]
    WIND    =[Mul.NORM,Mul.SUPE,Mul.WEAK,Mul.IMMU,Mul.EFFC,Mul.NORM,Mul.IMMU,Mul.IMMU,Mul.WEAK,Mul.NORM,Mul.WEAK,Mul.NORM]
    ELECTRIC=[Mul.NORM,Mul.CRIT,Mul.NORM,Mul.IMMU,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM,Mul.SUPE,Mul.CRIT,Mul.NORM]
    ICE     =[Mul.NORM,Mul.SUPE,Mul.EFFC,Mul.NORM,Mul.SUPE,Mul.NORM,Mul.NORM,Mul.NORM,Mul.WEAK,Mul.SUPE,Mul.NORM,Mul.EFFC]
    GHOST   =[Mul.NORM,Mul.IMMU,Mul.EFFC,Mul.NORM,Mul.SUPE,Mul.WEAK,Mul.NORM,Mul.EFFC,Mul.NORM,Mul.CRIT,Mul.EFFC,Mul.IMMU]
    DARKNESS=[Mul.NORM,Mul.WEAK,Mul.IMMU,Mul.SUPE,Mul.SUPE,Mul.NORM,Mul.WEAK,Mul.NORM,Mul.WEAK,Mul.NORM,Mul.NORM,Mul.CRIT]
    METAL   =[Mul.NORM,Mul.WEAK,Mul.WEAK,Mul.NORM,Mul.CRIT,Mul.SUPE,Mul.NORM,Mul.EFFC,Mul.NORM,Mul.NORM,Mul.NORM,Mul.NORM]
    LIGHT   =[Mul.NORM,Mul.WEAK,Mul.IMMU,Mul.NORM,Mul.WEAK,Mul.NORM,Mul.NORM,Mul.WEAK,Mul.CRIT,Mul.CRIT,Mul.NORM,Mul.NORM]
    
    #SAME ORDER AS ABOVE SO CAN INDEX INTO LIST
    final={
        Types.NORMAL:NORMAL,
        Types.WATER:WATER,
        Types.FIRE:FIRE,
        
        Types.EARTH:EARTH,
        Types.PLANT:PLANT,
        Types.WIND:WIND,
        Types.ELECTRIC:ELECTRIC,
        Types.ICE:ICE,
        Types.GHOST:GHOST,
        Types.DARKNESS:DARKNESS,
        Types.LIGHT:LIGHT,
        Types.METAL:METAL
    }