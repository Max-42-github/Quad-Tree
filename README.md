# Quad-Tree
Implementation of Quad Tree Data structure from scratch along with visualization using Python 3.12.3

## The implementation is divided into 3 classes : 
* **"Point"** Class : to create instances of points using (x,y) argument
* **"Rectangle"** Class : to define the Boundary of each nodes.
* **"QuadTree"** Class : this is the main class that creates an instance of a Quad-Tree Data Structure.

## QuadTree Class:
To initialize the QuadTree Class we need to pass the following : 
* <Rectangle Class> : To set the boundary of the parent node
* <Capacity (By default it is 4)> : number of particle inserted after which subdivision takes place
* <drawing> : to enable drawing the subdivision of child node along with the points, in a plot figure window (By default it is True, set to False to disable plotting)
* <Number of Particle> : (By Default it is set to N = 1000)

The Quad Class also contains function that are use to setup the quad tree :
* QuadTree.insert(<Point_Class>) : is used to pass in the particles in the tree
* QuadTree.show() : prints a structured tree like structre of the node and their particle
* QuadTree.draw() : Creates a plot of the node subdivision along with the points in X-Y plane.
