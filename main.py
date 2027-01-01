
from classes.monster import Monster
from classes.trainer import Trainer
from classes.move import Move, MoveContactTypes, MoveEffects
from logPrinter.logPrinter import _Colors
from data.types import Types

import random

def getValidInput(quest:str,reason:str,inputType:type,ranges:list[list|str]):
    """
    Range start, end included
    """
    userInput=inputType(input(quest))
    if inputType==str:
        while userInput not in ranges:
            print(reason)
            userInput=inputType(input(quest))
        return userInput
    while not any(start <= userInput <= end for start, end in ranges):
        print(reason)
        userInput=inputType(input(quest))
    print("")
    return userInput

def printTeam(team:list[Monster], exclude:int):
    for i,mon in enumerate(team):
        if mon is not None:
            if i==exclude:
                print(f"[*] {mon.getName()}[{"/".join(mon.getType())}]\tHP: {mon.curHp}/{mon.getMaxHp()}")
            else:
                print(f"[{i}] {mon.getName()}[{"/".join(mon.getType())}]\tHP: {mon.curHp}/{mon.getMaxHp()}")
        else:
            print("[#]")

def evalWeakness(attackType:str,defType:str):
    from classes.weakness import Weakness
    return Weakness.final[attackType][list(Weakness.final.items()).index(defType)]
    

def evalMove(attacker:Monster,reciever:Monster,move:Move):
    ignorHitChance=MCT.TargetingType.IGNO_CHANCE in move.getContactType()
    hitChanceSpeedBoost=attacker.getSpeed()-reciever.getSpeed() #-100 - 100
    baseDamage=attacker.getNormDam()-reciever.getNormDef() #0 - 100
    specDamage=attacker.getSpecDam()-reciever.getSpecDef() #0 - 100
    weaknessMult=evalWeakness(move.getType(),reciever.getType()) # 0.0 - 2.5 and math.inf
    
    #does move hit:
    aLuck=attacker.statuses
    rLuck=reciever.statuses
    moveAc=move.getAcc()+hitChanceSpeedBoost/100 #this bigger=better
    hit=moveAc>=random.random()
    
    if ignorHitChance or hit:
        for effect in move.getEffect():
            if effect==ME.DAMAGE:
                reciever.curHp-=baseDamage+specDamage*weaknessMult
    
def evalItem():
    pass

def fight(trainer1:Trainer, trainer2:Trainer,starts:int=0):
    userInput=None
    userInput2=None
    turn=starts
    curTrainer=None
    trainer1.activeMon=0
    trainer2.activeMon=0
    print(f"{trainer1.getName()} sent out: {trainer1.team[trainer1.activeMon].getName()}!")
    print(f"{trainer2.getName()} sent out: {trainer2.team[trainer2.activeMon].getName()}!")
    while any(mon.curHp!=0 for mon in trainer1.team) and any(mon.curHp!=0 for mon in trainer2.team):
        if turn==0:
            curTrainer=trainer1
            otherTrainer=trainer2
        else:
            curTrainer=trainer2
            otherTrainer=trainer1
        validTurnDone=False
        halfTurn=False
        alreadySentBack=False
        curTrainerName=curTrainer.getName()
        print(f"{_Colors.GREEN}It's {_Colors.UNDERLINE+_Colors.BOLD+curTrainerName}'s turn!{_Colors.END}")
        print(f"{_Colors.RED+_Colors.UNDERLINE+_Colors.BOLD}Enemy Mosters:{_Colors.END}")
        otherMon=otherTrainer.activeMon
        otherMon=otherTrainer.team[otherMon]
        print(f"{_Colors.BOLD+_Colors.UNDERLINE}Front{_Colors.END}: {otherMon.getName()}[{"/".join(otherMon.getType())}] {_Colors.BOLD}HP{_Colors.END}: {otherMon.curHp}/{otherMon.getMaxHp()}")
        otherMon=otherTrainer.backMon
        print(f"{_Colors.BOLD+_Colors.UNDERLINE}Back{_Colors.END}: ",end="")
        if otherMon is not None:
            otherMon=otherTrainer.team[otherMon]
            print(f"{otherMon.getName()}[{"/".join(otherMon.getType())}] {_Colors.BOLD}HP{_Colors.END}: {otherMon.curHp}/{otherMon.getMaxHp()}")
        else:
            print("")
        
        print(f"{_Colors.GREEN+_Colors.UNDERLINE+_Colors.BOLD}Your Mosters:{_Colors.END}")
        otherMon=curTrainer.activeMon
        otherMon=curTrainer.team[otherMon]
        print(f"{_Colors.BOLD+_Colors.UNDERLINE}Front{_Colors.END}: {otherMon.getName()}[{"/".join(otherMon.getType())}] {_Colors.BOLD}HP{_Colors.END}: {otherMon.curHp}/{otherMon.getMaxHp()}")
        otherMon=curTrainer.backMon
        print(f"{_Colors.BOLD+_Colors.UNDERLINE}Back{_Colors.END}: ",end="")
        print("")
        if otherMon is not None:
            otherMon=curTrainer.team[otherMon]
            print(f"{otherMon.getName()}[{"/".join(otherMon.getType())}] {_Colors.BOLD}HP{_Colors.END}: {otherMon.curHp}/{otherMon.getMaxHp()}")
        else:
            print("")
        #if no other mon is available move the back one into front
        if list(curTrainer.aliveCount().values()).count(1)==1 and curTrainer.backMon is not None:
            curTrainer.activeMon=curTrainer.backMon
            curTrainer.backMon=None
            print(f"{curTrainer.getName()} was forced to move {curTrainer.team[curTrainer.activeMon].getName()} to the front.")
        while not validTurnDone:
            if curTrainer.getIsAi():
                curTrainer.AITick()
            else:
                if curTrainer.activeMon is None:
                    printTeam(curTrainer.team,curTrainer.backMon)
                    userInput=getValidInput("Select a Monster to send out: ","Invalid input.",int,[[0,curTrainer.backMon-1],[curTrainer.backMon+1,len(curTrainer.team)-1]])
                    curTrainer.activeMon=userInput
                    if curTrainer.backMon==userInput:
                        curTrainer.backMon=None
                    if halfTurn==True:
                        validTurnDone=True
                else: #mon is out
                    curMon=curTrainer.team[curTrainer.activeMon]
                    i=0
                    for move in curMon.moves:
                        print(f"{_Colors.BOLD}[{i}]{_Colors.END} {move.getName()}[{move.getType()}]")
                        i+=1
                    print("")
                    if not alreadySentBack:
                        print(f"{_Colors.BOLD}[{i}]{_Colors.END} Move the Monster to backline")
                    print(f"{_Colors.BOLD}[{i+1}]{_Colors.END} Use item")
                    print(f"{_Colors.BOLD}[{i+2}]{_Colors.END} Team")
                    selectedMove=getValidInput("Select a move: ","Invalid input.",int,([[0,i-1],[i+1,i+2]] if alreadySentBack else [[0,i+2]]))
                    if selectedMove==i: #move mon to backline
                        print(f"{curTrainerName} sent {curTrainer.team[curTrainer.activeMon].getName()} to backline!")
                        if curTrainer.backMon is None:
                            curTrainer.backMon=curTrainer.activeMon
                            curTrainer.activeMon=None
                            halfTurn=True
                        else:
                            print(f"{_Colors.PURPLE}There is already a Monster in the backline.\n[0]Swap them\n[1]Send the old one to Holder\n{_Colors.END}")
                            userInput=getValidInput("","Invalid input.",int,[[0,1]])
                            if userInput==0:
                                print(f"{curTrainerName} swapped the front- and backline Monsters")
                                temp=curTrainer.backMon
                                curTrainer.backMon=curTrainer.activeMon
                                curTrainer.activeMon=temp
                                print("validTurnDone set B")
                                validTurnDone=True
                            else:
                                print(f"{curTrainerName} sent {curTrainer.team[curTrainer.activeMon].getName()} to backline!")
                                curTrainer.backMon=curTrainer.activeMon
                                curTrainer.activeMon=None
                                halfTurn=True
                        alreadySentBack=True
                    elif selectedMove==i+1: #items
                        i=0
                        for item, count in curTrainer.items.items():
                            print(f"[{i}] {item.getName()}:\t{count}")
                            i+=1
                        print(f"[{i+1}] Back")
                        userInput=getValidInput("Select an item to use.","Invalid input.",int,[[0,i+1]])
                        if userInput!=i+1:
                            evalItem()
                    elif selectedMove==i+2: #team
                        printTeam(curTrainer.team,curTrainer.activeMon)
                        userInput=getValidInput("Select a monster to send out: ","Invalid input.",int,[[0,curTrainer.activeMon-1],[curTrainer.activeMon+1,len(curTrainer.team)-1]])
                        userInput2=getValidInput(f"Where to send it.\n{_Colors.BOLD}[0]{_Colors.END} to front\n{_Colors.BOLD}[1]{_Colors.END} to back","Invalid input.",int,[[0,1]])
                        if userInput2==0:
                            curTrainer.activeMon=userInput
                            print(f"{curTrainerName} sent {curTrainer.team[curTrainer.activeMon].getName()} to the front!")
                        else:
                            curTrainer.backMon=userInput
                            print(f"{curTrainerName} sent {curTrainer.team[curTrainer.backMon].getName()} to the front!")
                    else: #mon move selected
                        enemyFront=otherTrainer.team[otherTrainer.activeMon]
                        if otherTrainer.backMon is not None:
                            enemyBack=otherTrainer.team[otherTrainer.backMon]
                        else:
                            enemyBack=None
                        ownFront=curTrainer.team[curTrainer.activeMon]
                        
                        extra=(
                            (f"[0]Enemy front: {enemyFront.getName()}[{"/".join(enemyFront.getType())}] {enemyFront.curHp}/{enemyFront.getMaxHp()}\n" if curMon.moves[selectedMove].getCanTarget()[0] else "")
                            ((f"[1]Enemy back: {enemyBack.getName()}[{"/".join(enemyBack.getType())}] {enemyBack.curHp}/{enemyBack.getMaxHp()}\n" if enemyBack is not None else "") if curMon.moves[selectedMove].getCanTarget()[1] else "")
                            (f"[2]Own front: {ownFront.getName()}[{"/".join(ownFront.getType())}] {ownFront.curHp}/{ownFront.getMaxHp()}\n" if curMon.moves[selectedMove].getCanTarget()[2] else "")
                        )
                        userInput2=getValidInput(f"Select a target:\n{extra}","Invalid target.",int,[0,1])
                        if userInput2==0:
                            userInput2=otherTrainer.activeMon
                        elif userInput2==1:
                            userInput2=otherTrainer.backMon
                        elif userInput2==2:
                            userInput2=curTrainer.backMon
                        target=otherTrainer.team[userInput2]
                        print(f"{curMon.getName()} used {curMon.moves[selectedMove].getName()} on {target.getName()}")
                        evalMove(curMon,target,curMon.moves[selectedMove])
                
                
                
                
                        if curTrainer.backMon is not None:
                            curMon=curTrainer.team[curTrainer.backMon]
                            i=0
                            for move in curMon.moves:
                                print(f"[{i}] {move.getName()}[{move.getType()}]")
                                i+=1
                            selectedMove=getValidInput("Select a move for backline Monster: ","Invalid input.",int,[[0,i-1]])
                            #mon move selected
                            print(f"{curMon.getName()} used {curMon.moves[selectedMove].getName()}")
                            userInput2=otherTrainer.activeMon
                            if otherTrainer.backMon is not None:
                                enemyFront=otherTrainer.team[otherTrainer.activeMon]
                                if otherTrainer.backMon is not None:
                                    enemyBack=otherTrainer.team[otherTrainer.backMon]
                                else:
                                    enemyBack=None
                                ownFront=curTrainer.team[curTrainer.activeMon]
                                if otherTrainer.backMon is not None:
                                    ownBack=curTrainer.team[curTrainer.backMon]
                                else:
                                    ownBack=None
                                
                                extra=(
                                    (f"[0]Enemy front: {enemyFront.getName()}[{"/".join(enemyFront.getType())}] {enemyFront.curHp}/{enemyFront.getMaxHp()}\n" if curMon.moves[selectedMove].getCanTarget()[0] else "")
                                    ((f"[1]Enemy back: {enemyBack.getName()}[{"/".join(enemyBack.getType())}] {enemyBack.curHp}/{enemyBack.getMaxHp()}\n" if enemyBack is not None else "") if curMon.moves[selectedMove].getCanTarget()[1] else "")
                                    (f"[2]Own front: {ownFront.getName()}[{"/".join(ownFront.getType())}] {ownFront.curHp}/{ownFront.getMaxHp()}\n" if curMon.moves[selectedMove].getCanTarget()[2] else "")
                                    ((f"[3]Own back: {ownBack.getName()}[{"/".join(ownBack.getType())}] {ownBack.curHp}/{ownBack.getMaxHp()}" if ownBack is not None else "") if curMon.moves[selectedMove].getCanTarget()[3] else "")
                                )
                                ranges=[]
                                if "[0]" in extra:
                                    ranges.append([0,0])
                                if "[1]" in extra:
                                    ranges.append([1,1])
                                if "[2]" in extra:
                                    ranges.append([2,2])
                                if "[3]" in extra:
                                    ranges.append([3,3])
                                userInput2=getValidInput(f"Select a target:\n{extra}","Invalid target.",int,ranges)
                                if userInput2==0:
                                    userInput2=otherTrainer.activeMon
                                elif userInput2==1:
                                    userInput2=otherTrainer.backMon
                                elif userInput2==2:
                                    userInput2=curTrainer.backMon
                                else:
                                    userInput2=curTrainer.backMon
                                
                                target=otherTrainer.team[userInput2]
                                print(f"{curMon.getName()} used {curMon.moves[selectedMove].getName()} on {target.getName()}")
                                evalMove(curMon,target,curMon.moves[selectedMove])
        turn=1-turn
        print("")
            

if __name__ == "__main__":
    #{"enF":True,"enB":True,"owF":True,"owB":True}
    MCT=MoveContactTypes
    ME=MoveEffects
    move01=Move("Tackle",Types.NORMAL,1.0,MCT.PHYS_FORCE,[{ME.DAMAGE:6}],"",{"enF":True})
    move02=Move("Posinous Water",Types.WATER,0.5,MCT.PHYS_AIM,[{ME.POISONED_FOR:2}],"",{"enF":True,"enB":True})
    move06=Move("Tough Luck",Types.EARTH,0.5,MCT.PSY_FORCE,[{ME.DEFFENSE:1,ME.LUCK:1}],"",{"enF":True,"enB":True})
    move03=Move("Posion",Types.PLANT,0.5,MCT.PHYS_AIM,[{ME.POISONED_FOR:3}],"",{"enF":True,"enB":True})
    move04=Move("Nice Posion",Types.PLANT,0.5,MCT.PHYS_AIM,[{ME.NICE_POISONED_FOR:3}],"",{"enF":True,"enB":True,"owF":True})
    move05=Move("Heal",Types.EARTH,1.0,MCT.PSY_FORCE,[{ME.HEAL:5}],"",{"owF":True,"owB":True,"self":True})
    
    move07=Move("Life Drain",Types.WATER,1.0,MCT.PHYS_FORCE,[{ME.HEAL_SELF:5,ME.DAMAGE:5,ME.LUCK:1}],"",{"enF":True,"enB":True,"owF":True,"owB":True})
    move08=Move("Flames",Types.FIRE,0.5,MCT.PHYS_AIM,[{ME.DAMAGE:5,"burn":3}],"",{"enF":True,"enB":True,"owF":True,"owB":True})
    move09=Move("Whirls",Types.WIND,1.0,MCT.PHYS_FORCE,[{"dizzy":5,ME.DAMAGE:10}],"",{"enF":True,"enB":True,"owF":True,"owB":True})
    move0A=Move("Heat Drain",Types.FIRE,1.0,MCT.PSY_FORCE,[{ME.SPEED:-2,ME.DAMAGE:5}],"",{"enF":True,"enB":True,"owF":True,"owB":True})
    
    m1=Monster("Tank 1",10,10,10,10,10,10,[Types.NORMAL,Types.EARTH],[move01,move06])
    m2=Monster("Tank 2",10,10,10,10,10,10,[Types.WATER],[move02,move07])
    m3=Monster("Damage 1",10,10,10,10,10,10,[Types.EARTH,Types.FIRE],[move0A,move08])
    m3=Monster("Healer 1",10,10,10,10,10,10,[Types.WATER,Types.PLANT],[move03,move04])
    t1=Trainer("Red",[m3,m1],100,{},False)
    t2=Trainer("Blue",[m2],100,{},True)
    fight(t1,t2,0)



