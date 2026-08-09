//unfinished
import math
pi = math.pi

class RectPrism:
  def __init__ (self, dimension_1, dimension_2, dimension_3):
   self.dimensions = {"length" : dimension_1, "width": dimension_2, "height": dimension_3}
    
  def get_Volume(self):
    return self.dimensions["length"] * self.dimensions["width"] * self.dimensions["height"]

  def get_Surface_Area(self):
    return (self.dimesions[**2 + self.width**2)**0.5
    

class Sphere:
  def __init__ (self, radius):
    self.radius = radius

  def get_volume(self):
    return (4/3) * pi * self.radius**3

  def get_area(self):
    return 4 * pi * self.radius**2

  def get_circumference(self):
    return 2 * pi * self.radius

