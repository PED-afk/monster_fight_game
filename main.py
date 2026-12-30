
from classes.monster import Monster
from classes.trainer import Trainer
from classes.move import Move
from logPrinter.logPrinter import _Colors

def getValidInput(quest:str,reason:str,inputType:type,ranges:list[list]):
    userInput=inputType(input(quest))
    while any(start < userInput < end for start, end in ranges):
        print(reason)
        userInput=inputType(input(quest))
    return userInput

def fight(trainer1:Trainer, trainer2:Trainer,starts:int=0):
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
        curTrainerName=curTrainer.getName()
        print(f"{_Colors.GREEN}It's {curTrainerName}'s turn!{_Colors.END}")
        print(f"{_Colors.RED}Enemy Mosters:{_Colors.END}")
        otherMon=otherTrainer.activeMon
        otherMon=otherTrainer.team[otherMon]
        print(f"Front: {otherMon.getName()}[{"/".join(otherMon.getType())}] {otherMon.curHp}/{otherMon.getMaxHp()}")
        otherMon=otherTrainer.backMon
        print("Back: ",end="")
        if otherMon is not None:
            otherMon=otherTrainer.team[otherMon]
            print(f"{otherMon.getName()}[{"/".join(otherMon.getType())}] {otherMon.curHp}/{otherMon.getMaxHp()}")
        else:
            print("")
        
        print(f"{_Colors.GREEN}Your Mosters:{_Colors.END}")
        otherMon=otherTrainer.activeMon
        otherMon=otherTrainer.team[otherMon]
        print(f"Front: {otherMon.getName()}[{"/".join(otherMon.getType())}] {otherMon.curHp}/{otherMon.getMaxHp()}")
        otherMon=otherTrainer.backMon
        print("Back: ",end="")
        if otherMon is not None:
            otherMon=otherTrainer.team[otherMon]
            print(f"{otherMon.getName()}[{"/".join(otherMon.getType())}] {otherMon.curHp}/{otherMon.getMaxHp()}")
        else:
            print("")
        if list(curTrainer.aliveCount().values()).count(1)==1 and curTrainer.backMon is not None:
            curTrainer.activeMon=curTrainer.backMon
            curTrainer.backMon=None
            print(f"{curTrainer.getName()} moved {curTrainer.team[curTrainer.activeMon].getName()} to the front.")
        while not validTurnDone:
            if curTrainer.activeMon is None:
                for i,mon in enumerate(curTrainer.team):
                    print(f"[{i}] {mon.getName()}[{"/".join(mon.getType())}]\t{mon.curHp}/{mon.getMaxHp()}")
                userInput=getValidInput("Select a Monster to send out: ","Invalid input.",int,[[0,len(curTrainer.team)-1]])
                curTrainer.activeMon=userInput
                if curTrainer.backMon==userInput:
                    curTrainer.backMon=None
                if halfTurn==True:
                    validTurnDone=True
            else: #mon is out
                curMon=curTrainer.team[curTrainer.activeMon]
                if curTrainer.setNewActive:
                    print(f"{curTrainerName} sent out: {curTrainer.team[curTrainer.activeMon].getName()}!")
                    curTrainer.setNewActive=False
                if curTrainer.getIsAi():
                    curTrainer.AITick()
                else:
                    i=0
                    for move in curMon.moves:
                        print(f"[{i}] {move.getName()}[{move.getType()}]")
                        i+=1
                    print("")
                    print(f"[{i}] Move the Monster to backline")
                    print(f"[{i+1}] Use item")
                    print(f"[{i+2}] Team")
                    selectedMove=getValidInput("Select a move: ","Invalid input.",int,[[0,i+1]])
                    if selectedMove==i: #move mon to backline
                        print(f"{curTrainerName} sent {curTrainer.team[curTrainer.activeMon].getName()} to backline!")
                        if curTrainer.backMon==-1:
                            curTrainer.backMon=curTrainer.activeMon
                            curTrainer.activeMon=-1
                            halfTurn=True
                        else:
                            print("There is already a Monster in the backline.\n[0]Swap them\n[1]Send the old one to Holder\n")
                            userInput=getValidInput("","Invalid input.",int,[[0,1]])
                            if userInput==0:
                                print(f"{curTrainerName} swapped the front- and backline Monsters")
                                temp=curTrainer.backMon
                                curTrainer.backMon=curTrainer.activeMon
                                curTrainer.activeMon=temp
                                validTurnDone=True
                            else:
                                print(f"{curTrainerName} sent {curTrainer.team[curTrainer.activeMon].getName()} to backline!")
                                curTrainer.backMon=curTrainer.activeMon
                                curTrainer.activeMon=-1
                                halfTurn=True
                    elif selectedMove==i+1: #items
                        i=0
                        for item, count in curTrainer.items.items():
                            print(f"[{i}] {item.getName()}:\t{count}")
                            i+=1
                        print(f"[{i+1}] Back")
                        userInput=getValidInput("Select an item to use.","Invalid input.",int,[[0,i+1]])
                        #put use item function here
                    elif selectedMove==i+2: #team
                        for i,mon in enumerate(curTrainer.team):
                            if curTrainer.activeMon==i:
                                print(f"[*] {mon.getName()}[{"/".join(mon.getType())}]\t{mon.curHp}/{mon.getMaxHp()}")
                            else:
                                print(f"[{i}] {mon.getName()}[{"/".join(mon.getType())}]\t{mon.curHp}/{mon.getMaxHp()}")
                        userInput=getValidInput("Select a monster to send out: ","Invalid input.",int,[[0,curTrainer.activeMon-1],[curTrainer.activeMon+1,len(curTrainer.team)-1]])
                    else: #mon move selected
                        pass
        
        print("")
            

if __name__ == "__main__":
    move1=Move("Test move","Normal",1.0,[{"damage":10}])
    move2=Move("Test move","Water",0.5,[{"posion":2}])
    move3=Move("Test move","Earth",1.0,[{"heal":10}])
    m1=Monster("Test mon 1",10,10,10,10,10,10,"Normal",[move1])
    m2=Monster("Test mon 2",10,10,10,10,10,10,"Water",[move2])
    m3=Monster("Test mon 3",10,10,10,10,10,10,["Earth","Fire"],[move2,move3])
    t1=Trainer("Trainer 1",[m1,m2],100,False)
    t2=Trainer("Trainer 2",[m3],100,True)
    fight(t1,t2,0)



