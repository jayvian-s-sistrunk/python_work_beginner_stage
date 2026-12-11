#unfinished
import math #math module allows us to do calculations
pi = math.pi #store pi in memory

class RectPrism: #create a rectangular prism class with 3 dimensions
  def __init__ (self, dimension_1, dimension_2, dimension_3):
   self.dimensions = {"length" : dimension_1, "width": dimension_2, "height": dimension_3}
    
  def get_Volume(self): #takes the volume of the rectangular prism
    return self.dimensions["length"] * self.dimensions["width"] * self.dimensions["height"]

  def get_Surface_Area(self): #gets the surface area of the rectangular prism
    return 2 * (self.dimensions["length"] * self.dimensions["width"] + self.dimensions["length"] * self.dimensions["height"] + self.dimensions["width"] * self.dimensions["height"])
    

class Sphere: #create a sphere class with the radius
  def __init__ (self, radius):
    self.radius = radius

  def get_volume(self): #gets the volume
    return (4/3) * pi * self.radius**3

  def get_area(self): #gets the area
    return 4 * pi * self.radius**2

  def get_circumference(self): #gets the circumference
    return 2 * pi * self.radius

