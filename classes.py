class Node:
    def __init__(self, v=-1):
        self.__v = v
    def getV(self):
        return self.__v
    def setV(self, v=1):
        self.__v = v
#-1 or 1

class Edge:
    def __init__(self, node1, node2, w):
        self.node1 = node1
        self.node2 = node2
        self.w = w
    def getE(self):
        self.__e = self.node1.getV()*self.node2.getV()*self.w
        return self.__e


class Network:
    def __init__(self, edges):
        self.edges:[Edge] = edges
        self.__e = 0

    def __updateE(self):
        self.__e = 0
        for i in self.edges:
            self.__e += i.getE()

    def getE(self):
        self.__updateE()
        return self.__e



class InitStruct:
    def __init__(self, node_list=None, weight_matrix=None):
        self.node_list = node_list
        self.w = weight_matrix
    
    def loadFromJson(self, path):
        import json
        with open(path, "r") as f:
            data = json.load(f)
        self.node_list = data["node_list"]
        self.w = data["weight_matrix"]


class Init:
    def __init__(self, init_struct):
        self.node_list = []
        for i in init_struct.node_list:
            self.node_list.append(Node(i))
        self.edges = []
        for i in range(0, len(self.node_list)):
            for j in range(i+1, len(self.node_list)):
                w = init_struct.w[i][j]
                self.edges.append(Edge(self.node_list[i], self.node_list[j], w))
        self.network = Network(self.edges)
    def getNetwork(self):
        return self.network




    
