
from classes.monster import Monster
from data.types import Types
from data.moves import *


m1=Monster("Tank 1",10,10,10,10,10,10,[Types.NORMAL,Types.EARTH],[TACKLE,TOUGH_LUCK],{})
m2=Monster("Tank 2",10,10,10,10,10,10,[Types.WATER],[POSINOUS_WATER,BUCKET_O_WATER],{})
m3=Monster("Damage 1",10,10,10,10,10,10,[Types.EARTH,Types.FIRE],[FLAMES,HEAT_DRAIN,DRY],{})
m4=Monster("Healer 1",10,10,10,10,10,10,[Types.WATER,Types.PLANT],[POSINOUS_WATER,NICE_POSION,LIFE_DRAIN],{})