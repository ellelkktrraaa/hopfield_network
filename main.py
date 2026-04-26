INPUT_FILE = "test\\test.ht"
MODE = "remember"
#we need matplot to visualize
import matplotlib
from classes import *

def remember(net_work:Network):
    pass

def recall(net_work:Network):
    pass

def main():
    init_struct = InitStruct()
    init_struct.loadFromJson("init.json")

    init = Init(init_struct)
    net_work = init.getNetwork

    if(MODE == "remember"):
        remember(net_work)


    

if __name__ == "__main__" :
    main()