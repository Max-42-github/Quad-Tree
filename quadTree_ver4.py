## Quad tree Data structre implementation

## ADDing visualization

import numpy as np
import matplotlib.pyplot as plt

class Point:
    
    def __init__(self, x, y):
        self.xPos = x
        self.yPos = y


class Rectangle:

    def __init__(self, xmin, xmax, ymin, ymax):
        self.xmin = xmin
        self.xmax = xmax
        self.ymin = ymin
        self.ymax = ymax

    def isInside(self, point):
        if point.xPos >= self.xmin and point.xPos < self.xmax:
            if point.yPos >= self.ymin and point.yPos < self.ymax:
                return True
            return False
        return False


class QuadTree:

    figInit = False

    def __init__(self, boundary, n = 4, drawing = True, N = 1000):
        self.boundary = boundary
        self.capacity = n
        self.points = []
        self.divided = False
        self.drawing = drawing
        self.N = N

        if drawing:
            if not QuadTree.figInit:
                self.createFig()
                QuadTree.figInit = True

    def createFig(self):
        # Creating the window
        fig = plt.figure(figsize = (7,7))
        # Drawing the outter most rectangle
        plt.plot([self.boundary.xmin,self.boundary.xmax,self.boundary.xmax,self.boundary.xmin,self.boundary.xmin],
                 [self.boundary.ymin,self.boundary.ymin,self.boundary.ymax,self.boundary.ymax,self.boundary.ymin],
                 '-',c = 'k', linewidth = 0.5)
        # setting limit
        plt.xlim((self.boundary.xmin-10, self.boundary.xmax+10))
        plt.ylim((self.boundary.ymin-10, self.boundary.ymax+10))
        plt.title(f"Quad Tree for N = {self.N}")
        plt.xlabel("x axis")
        plt.ylabel("y axis")


    def draw(self):
        for point in self.points:
            plt.scatter(point.xPos, point.yPos, s = 1, c = 'r')
        
        if self.divided:

            xmid = (self.boundary.xmin + self.boundary.xmax)/2
            ymid = (self.boundary.ymin + self.boundary.ymax)/2
            plt.plot([xmid, xmid],[self.boundary.ymin, self.boundary.ymax],'-',c = 'k', linewidth = 0.5)
            plt.plot([self.boundary.xmin, self.boundary.xmax],[ymid, ymid],'-',c = 'k', linewidth = 0.5)
            
            self.northeast.draw()
            self.northwest.draw()
            self.southeast.draw()
            self.southwest.draw()
        

    def show(self, level = 0):
        levelGap = "   " * level
        print(f"{levelGap} level : {level}")
        pointCoordinate_arr = [(self.points[i].xPos,self.points[i].yPos) for i in range(len(self.points))]
        print(f"{levelGap} points : {pointCoordinate_arr}\n")

        if self.divided:
            level += 1
            self.northeast.show(level)
            self.northwest.show(level)
            self.southeast.show(level)
            self.southwest.show(level)


    def subdivide(self):
        xmid = (self.boundary.xmin + self.boundary.xmax)/2
        ymid = (self.boundary.ymin + self.boundary.ymax)/2
        
        self.northeast = QuadTree(Rectangle(xmid,self.boundary.xmax,ymid,self.boundary.ymax))
        self.northwest = QuadTree(Rectangle(self.boundary.xmin,xmid,ymid,self.boundary.ymax))
        self.southeast = QuadTree(Rectangle(xmid,self.boundary.xmax,self.boundary.ymin,ymid))
        self.southwest = QuadTree(Rectangle(self.boundary.xmin,xmid,self.boundary.ymin,ymid))
        self.divided = True


    def insert(self, point):
        if self.boundary.isInside(point):
            if len(self.points) < self.capacity and not self.divided:
                self.points.append(point)
                return True
            else:
                if not self.divided:
                    self.subdivide()

                    old_point_list = self.points
                    self.points = []

                    for old_point in old_point_list:
                        self.insert(old_point)

                if self.northeast.insert(point):
                    return True
                if self.northwest.insert(point):
                    return True
                if self.southeast.insert(point):
                    return True
                if self.southwest.insert(point):
                    return True
                
        else:
            return False

                    
Tree = QuadTree(Rectangle(0,200,0,200))

np.random.seed(42)

for i in range(1000):
    Tree.insert(Point(np.random.randint(0,200), np.random.randint(0,200)))

print(Tree.show())

Tree.draw()
plt.show()

            

