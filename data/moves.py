from classes.move import MoveContactTypes, MoveEffects, Move
from data.types import Types

MCT=MoveContactTypes
ME=MoveEffects

#NORMAL
TACKLE          =Move("Tackle",           Types.NORMAL,   1.0,  "Hit",  MCT.PHYS_AIM_SPEED,   6,  [],                                                   {"enF":True},"")
QUICK           =Move("Quick",            Types.NORMAL,   0.75, "Hit",  MCT.PHYS_FORCE,       3,  [{ME.SPEED:{"V":1,"L":2}}],                           {"enF":True},"")
BITE            =Move("Bite",             Types.NORMAL,   0.5,  "Hit",  MCT.PHYS_AIM_SPEED,   6,  [],                                                   {"enF":True},"")
RAGE            =Move("Rage",             Types.NORMAL,   1.0,  "Hit",  MCT.PHYS_FORCE,       0,  [{ME.DAMAGE:{"V":1,"L":4},ME.DEFENSE:{"V":-1,"L":2}}],{"self":True},"")
GROWL           =Move("Growl",            Types.NORMAL,   1.0,  "Hit",  MCT.PSY_AIM,          0,  [{ME.DAMAGE:{"V":-1,"L":3}}],                         {"self":True},"")
#WATER
POSINOUS_WATER  =Move("Posinous Water",   Types.WATER,    0.5,  "Hit",  MCT.PHYS_AIM,         6,  [{ME.POISONED:{"V":2,"L":4}}],                        {"enF":True,"enB":True},"")
BUCKET_O_WATER  =Move("Water Bucket",     Types.WATER,    0.5,  "Hit",  MCT.PHYS_AIM,         6,  [{ME.WET:{"V":1,"L":5}}],                             {"enF":True,"enB":True,"owF":True,"owB":True,"self":True},"")
#FIRE
DRY             =Move("Dry",              Types.FIRE,     1.0,  "Hit",  MCT.PHYS_FORCE,       0,  [{ME.BURN:{"V":0,"L":0}}],                            {"enF":True,"enB":True,"owF":True,"owB":True,"self":True},"")
FLAMES          =Move("Flames",           Types.FIRE,     0.5,  "Hit",  MCT.PHYS_AIM,         5,  [{ME.BURN:{"V":3,"L":4}}],                            {"enF":True,"enB":True},"")
HEAT_DRAIN      =Move("Heat Drain",       Types.FIRE,     1.0,  "Hit",  MCT.PSY_FORCE,        5,  [{ME.SPEED:{"V":-2,"L":4}}],                          {"enF":True,"enB":True},"")
#EARTH
TOUGH_LUCK      =Move("Tough Luck",       Types.EARTH,    0.5,  "Hit",  MCT.PSY_FORCE,        0,  [{ME.DEFENSE:{"V":1,"L":4},ME.LUCK:{"V":-1,"L":4}}],    {"enF":True,"enB":True},"")
HEAL            =Move("Heal",             Types.EARTH,    1.0,  "Hit",  MCT.PSY_FORCE,        -5, [],                             {"owF":True,"owB":True,"self":True},"")
#PLANT
POSION          =Move("Posion",           Types.PLANT,    0.5,  "Hit",  MCT.PHYS_AIM,         0,  [{ME.POISONED:{"V":2,"L":5}}],              {"enF":True,"enB":True},"")
NICE_POSION     =Move("Nice Posion",      Types.PLANT,    0.5,  "Hit",  MCT.PHYS_AIM,         0,  [{ME.NICE_POISONED:{"V":1,"L":10}}],         {"enF":True,"enB":True,"owF":True},"")
LIFE_DRAIN      =Move("Life Drain",       Types.PLANT,    1.0,  "Hit",  MCT.PHYS_FORCE,       5,  [{ME.HEAL_SELF:{"V":"d","L":0},ME.LUCK:{"V":1,"L":2}}],   {"enF":True,"enB":True,"owF":True,"owB":True,"self":False},"")
#WIND
WHIRLS          =Move("Whirls",           Types.WIND,     1.0,  "Hit",  MCT.PHYS_FORCE,       10, [{ME.CONFUSED:{"V":1,"L":5}}],              {"enF":True,"enB":True},"")
#ELECTRIC
#ICE
#GHOST
#DARKNESS
#LIGHT
#METAL
