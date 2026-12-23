
# Created by Joseph C. Richardson, GitHub.com

RGB = (
  '\033[38;2;255;0;0m',  # index 0 = red
  '\033[38;2;255;255;0m',  # index 1 = yellow
  '\033[38;2;0;0;255m',  # index 2 = blue
  '\033[38;2;0;255;0m',  # index 3 = green
  '\033[38;2;255;0;255m',  # index 4 = pink
  '\033[38;2;0;255;255m',  # index 5 = cyan
  '\033[38;2;255;255;255m')  # index 6 = white

polygons = (
  'Triangle',  # index[0]
  'Square',  # index[1]
  'Pentagon',  # index[2]
  'Hexagon',  # index[3]
  'Heptagon',  # index[4]
  'Octagon',  # index[5]
  'Nonagon',  # index[6]
  'Decagon',  # index[7]
  'Hendecagon',  # index[8]
  'Dodecagon',  # index[9]
  'Tridecagon',  # index[10]
  'Tetradecagon',  # index[11]
  'Pentadecagon',  # index[12]
  'Hexadecagon',  # index[13]
  'Heptadecagon',  # index[14]
  'Octadecagon',  # index[15]
  'Enneadecagon',  # index[16]
  'Icosagon')  # index[17]

shape_sides = (
  'three equal sides.',  # index[0]
  'four equal sides.',  # index[1]
  'five equal sides.',  # index[2]
  'six equal sides.',  # index[3]
  'seven equal sides.',  # index[4]
  'eight equal sides.',  # index[5]
  'nine equal sides.',  # index[6]
  'ten equal sides.',  # index[7]
  'eleven equal sides.',  # index[8]
  'twelve equal sides.',  # index[9]
  'thirteen equal sides.',  # index[10]
  'fourteen equal sides.',  # index[11]
  'fifteen equal sides.',  # index[12]
  'sixteen equal sides.',  # index[13]
  'seventeen equal sides.',  # index[14]
  'eighteen equal sides.',  # index[15]
  'nineteen equal sides.',  # index[16]
  'twenty equal sides.')  # index[17]

class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = colour  # three explicit attribute properties
    self.polygon = polygon
    self.sides = sides

print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = RGB[0]  # three implicit attribute properties
    self.polygon = polygons[0]
    self.sides = shape_sides[0]

print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring

print(getattr(Polygon_class('','',''),'colour','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = colour  # three explicit attribute properties
    self.polygon = polygon
    self.sides = sides

  def return_value(self):  # one parameter

    return self.colour,self.polygon,self.sides  # return explicit attribute property values

print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring

print(Polygon_class(RGB[0],polygons[0],shape_sides[0]).return_value()[0])
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = RGB[0]  # three implicit attribute properties
    self.polygon = polygons[0]
    self.sides = shape_sides[0]

  def return_value(self):  # one parameter

    return self.colour,self.polygon,self.sides  # return implicit attribute property values

print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring

print(Polygon_class('','','').return_value()[0])
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = colour  # one explicit attribute property

class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygon  # one explicit attribute property

class Sides_class:

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = sides  # one explicit attribute property

class Child_class:

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour,polygon,sides):  # four parameters

    Colour_class.__init__(self,colour)
    Polygon_class.__init__(self,polygon)
    Sides_class.__init__(self,sides)

print(getattr(Colour_class,'__doc__'))  # My Colour_class docstring
print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring
print(getattr(Sides_class,'__doc__'))  # My Sides_class docstring
print(getattr(Child_class,'__doc__'))  # My Child_class docstring

print(getattr(Colour_class(RGB[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Polygon_class(polygons[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Sides_class(shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = RGB[0]  # one implicit attribute property

class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygons[0]  # one implicit attribute property

class Sides_class:

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = shape_sides[0]  # one implicit attribute property

class Child_class:

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour,polygon,sides):  # four parameters

    Colour_class.__init__(self,colour)
    Polygon_class.__init__(self,polygon)
    Sides_class.__init__(self,sides)

print(getattr(Colour_class,'__doc__'))  # My Colour_class docstring
print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring
print(getattr(Sides_class,'__doc__'))  # My Sides_class docstring
print(getattr(Child_class,'__doc__'))  # My Child_class docstring

print(getattr(Colour_class(''),'colour','Sorry! Attribute not found:'))
print(getattr(Polygon_class(''),'polygon','Sorry! Attribute not found:'))
print(getattr(Sides_class(''),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class('','',''),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'sides','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = colour  # one explicit attribute properties

class Polygon_class(Colour_class):

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygon  # one explicit attribute properties

class Sides_class(Polygon_class):

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = sides  # one explicit attribute properties

class Child_class(Sides_class):

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour, polygon,sides):  # four parameters

    Colour_class.__init__(self, colour)
    Polygon_class.__init__(self, polygon)
    Sides_class.__init__(self, sides)

    super().__init__(sides)

print(getattr(Colour_class,'__doc__'))  # My Colour_class docstring
print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring
print(getattr(Sides_class,'__doc__'))  # My Sides_class docstring
print(getattr(Child_class,'__doc__'))  # My Child_class docstring

print(getattr(Colour_class(RGB[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Polygon_class(polygons[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Sides_class(shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = RGB[0]  # one implicit attribute property

class Polygon_class(Colour_class):

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygons[0]  # one implicit attribute property

class Sides_class(Polygon_class):

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = shape_sides[0]  # one implicit attribute property

class Child_class(Sides_class):

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour, polygon,sides):  # four parameters

    Colour_class.__init__(self, colour)
    Polygon_class.__init__(self, polygon)
    Sides_class.__init__(self, sides)

    super().__init__(sides)

print(getattr(Colour_class,'__doc__'))  # My Colour_class docstring
print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring
print(getattr(Sides_class,'__doc__'))  # My Sides_class docstring
print(getattr(Child_class,'__doc__'))  # My Child_class docstring

print(getattr(Child_class('','',''),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'sides','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = colour  # one explicit attribute property

  def return_value_one(self):  # one parameter

    return self.colour  # return explicit attribute property values

class Polygon_class(Colour_class):

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygon   # one explicit attribute property

  def return_value_two(self):  # one parameter

    return self.polygon  # return explicit attribute property values

class Sides_class(Polygon_class):

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = sides   # one explicit attribute property

  def return_value_three(self):  # one parameter

    return self.sides  # return explicit attribute property values

class Child_class(Sides_class):

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour, polygon,sides):  # four parameters

    Colour_class.__init__(self, colour)
    Polygon_class.__init__(self, polygon)
    Sides_class.__init__(self, sides)

    super().__init__(sides)

print(getattr(Colour_class,'__doc__'))  # My Colour_class docstring
print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring
print(getattr(Sides_class,'__doc__'))  # My Sides_class docstring
print(getattr(Child_class,'__doc__'))  # My Child_class docstring

print(getattr(Colour_class(RGB[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Polygon_class(polygons[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Sides_class(shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(Colour_class(RGB[0]).return_value_one())
print(Polygon_class(polygons[0]).return_value_two())
print(Sides_class(shape_sides[0]).return_value_three())

print(Child_class(RGB[0],polygons[0],shape_sides[0]).return_value_one())
print(Child_class(RGB[0],polygons[0],shape_sides[0]).return_value_two())
print(Child_class(RGB[0],polygons[0],shape_sides[0]).return_value_three())
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = RGB[0]   # one implicit attribute property

  def return_value_one(self):  # one parameter

    return self.colour  # return implicit attribute property values

class Polygon_class(Colour_class):

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygons[0]  # one implicit attribute property

  def return_value_two(self):  # one parameter

    return self.polygon  # return implicit attribute property values

class Sides_class(Polygon_class):

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = shape_sides[0]  # one implicit attribute property

  def return_value_three(self):  # one parameter

    return self.sides  # return implicit attribute property values

class Child_class(Sides_class):

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour, polygon,sides):  # four parameters

    Colour_class.__init__(self, colour)
    Polygon_class.__init__(self, polygon)
    Sides_class.__init__(self, sides)

    super().__init__(sides)

print(getattr(Colour_class,'__doc__'))  # My Colour_class docstring
print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring
print(getattr(Sides_class,'__doc__'))  # My Sides_class docstring
print(getattr(Child_class,'__doc__'))  # My Child_class docstring

print(getattr(Colour_class(''),'colour','Sorry! Attribute not found:'))
print(getattr(Polygon_class(''),'polygon','Sorry! Attribute not found:'))
print(getattr(Sides_class(''),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class('','',''),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'sides','Sorry! Attribute not found:'))

print(Colour_class('').return_value_one())
print(Polygon_class('').return_value_two())
print(Sides_class('').return_value_three())

print(Child_class('','','').return_value_one())
print(Child_class('','','').return_value_two())
print(Child_class('','','').return_value_three())
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = colour  # three explicit attribute properties
    self.polygon = polygon
    self.sides = sides

double_line_break = '\n\n'

instance = (
  getattr(Polygon_class,'__doc__')+double_line_break,
  getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'),
  getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'),
  getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(instance[0]+instance[1]+'The red',instance[2],'has',instance[3])  # non formatted string

print(f'{instance[0]}{instance[1]}The red {instance[2]} has {instance[3]}')  # the new f' string format
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = RGB[0]  # three implicit attribute properties
    self.polygon = polygons[0]
    self.sides = shape_sides[0]

double_line_break = '\n\n'

instance = (
  getattr(Polygon_class,'__doc__')+double_line_break,
  getattr(Polygon_class('','',''),'colour','Sorry! Attribute not found:'),
  getattr(Polygon_class('','',''),'polygon','Sorry! Attribute not found:'),
  getattr(Polygon_class('','',''),'sides','Sorry! Attribute not found:'))

print(instance[0]+instance[1]+'The red',instance[2],'has',instance[3])  # non formatted string

print(f'{instance[0]}{instance[1]}The red {instance[2]} has {instance[3]}')  # the new f' string format
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = colour  # three explicit attribute properties
    self.polygon = polygon
    self.sides = sides

  def return_value(self):  # one parameter

    return self.colour,self.polygon,self.sides  # return explicit attribute property values

double_line_break = '\n\n'

instance = (
  getattr(Polygon_class,'__doc__')+double_line_break,
  Polygon_class(RGB[0],polygons[0],shape_sides[0]).return_value()[0],
  Polygon_class(RGB[0],polygons[0],shape_sides[0]).return_value()[1],
  Polygon_class(RGB[0],polygons[0],shape_sides[0]).return_value()[2])

print(instance[0]+instance[1]+'The red',instance[2],'has',instance[3])  # non formatted string

print(f'{instance[0]}{instance[1]}The red {instance[2]} has {instance[3]}')  # the new f' string format

input('\nPress Enter to exit this program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = RGB[0]  # three implicit attribute properties
    self.polygon = polygons[0]
    self.sides = shape_sides[0]

  def return_value(self):  # one parameter

    return self.colour,self.polygon,self.sides  # return implicit attribute property values

double_line_break = '\n\n'

instance = (
  getattr(Polygon_class,'__doc__')+double_line_break,
  Polygon_class('','','').return_value()[0],
  Polygon_class('','','').return_value()[1],
  Polygon_class('','','').return_value()[2])

print(instance[0]+instance[1]+'The red',instance[2],'has',instance[3])  # non formatted string

print(f'{instance[0]}{instance[1]}The red {instance[2]} has {instance[3]}')  # the new f' string format

input('\nPress Enter to exit this program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = colour  # one explicit attribute property

class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygon  # one explicit attribute property

class Sides_class:

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = sides  # one explicit attribute property

class Child_class:

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour,polygon,sides):  # four parameters

    Colour_class.__init__(self,colour)
    Polygon_class.__init__(self,polygon)
    Sides_class.__init__(self,sides)

double_line_break = '\n\n'

instance = (
  getattr(Colour_class,'__doc__')+double_line_break,
  getattr(Polygon_class,'__doc__')+double_line_break,
  getattr(Sides_class,'__doc__')+double_line_break,
  getattr(Child_class,'__doc__')+double_line_break,

  getattr(Colour_class(RGB[0]),'colour','Sorry! Attribute not found:'),
  getattr(Polygon_class(polygons[0]),'polygon','Sorry! Attribute not found:'),
  getattr(Sides_class(shape_sides[0]),'sides','Sorry! Attribute not found:'),

  getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'),
  getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'),
  getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(instance[0]+instance[4]+'The red',instance[5],'has',instance[6])  # non formatted string

print(instance[0]+instance[7]+'The red',instance[8],'has',instance[9])  # non formatted string

print(f'{instance[0]}{instance[4]}The red {instance[5]} has {instance[6]}')  # the new f' string format

print(f'{instance[0]}{instance[7]}The red {instance[8]} has {instance[9]}')  # the new f' string format

input('\nPress Enter to exit this program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = RGB[0]  # one implicit attribute property

class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygons[0]  # one implicit attribute property

class Sides_class:

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = shape_sides[0]  # one implicit attribute property

class Child_class:

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour,polygon,sides):  # four parameters

    Colour_class.__init__(self,colour)
    Polygon_class.__init__(self,polygon)
    Sides_class.__init__(self,sides)

double_line_break = '\n\n'

instance = (
  getattr(Colour_class,'__doc__')+double_line_break,
  getattr(Polygon_class,'__doc__')+double_line_break,
  getattr(Sides_class,'__doc__')+double_line_break,
  getattr(Child_class,'__doc__')+double_line_break,

  getattr(Colour_class(''),'colour','Sorry! Attribute not found:'),
  getattr(Polygon_class(''),'polygon','Sorry! Attribute not found:'),
  getattr(Sides_class(''),'sides','Sorry! Attribute not found:'),

  getattr(Child_class('','',''),'colour','Sorry! Attribute not found:'),
  getattr(Child_class('','',''),'polygon','Sorry! Attribute not found:'),
  getattr(Child_class('','',''),'sides','Sorry! Attribute not found:'))

print(instance[0]+instance[4]+'The red',instance[5],'has',instance[6])  # non formatted string

print(instance[0]+instance[7]+'The red',instance[8],'has',instance[9])  # non formatted string

print(f'{instance[0]}{instance[4]}The red {instance[5]} has {instance[6]}')  # the new f' string format

print(f'{instance[0]}{instance[7]}The red {instance[8]} has {instance[9]}')  # the new f' string format

input('\nPress Enter to exit this program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = colour  # one explicit attribute property

  def return_value_one(self):  # one parameter

    return self.colour  # return explicit attribute property values

class Polygon_class(Colour_class):

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygon   # one explicit attribute property

  def return_value_two(self):  # one parameter

    return self.polygon  # return explicit attribute property values

class Sides_class(Polygon_class):

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = sides   # one explicit attribute property

  def return_value_three(self):  # one parameter

    return self.sides  # return explicit attribute property values

class Child_class(Sides_class):

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour, polygon,sides):  # four parameters

    Colour_class.__init__(self, colour)
    Polygon_class.__init__(self, polygon)
    Sides_class.__init__(self, sides)

    super().__init__(sides)

double_line_break = '\n\n'

instance = (
  getattr(Colour_class,'__doc__')+double_line_break,
  getattr(Polygon_class,'__doc__')+double_line_break,
  getattr(Sides_class,'__doc__')+double_line_break,
  getattr(Child_class,'__doc__')+double_line_break,

  getattr(Colour_class(RGB[0]),'colour','Sorry! Attribute not found:'),
  getattr(Polygon_class(polygons[0]),'polygon','Sorry! Attribute not found:'),
  getattr(Sides_class(shape_sides[0]),'sides','Sorry! Attribute not found:'),

  getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'),
  getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'),
  getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'),

  Colour_class(RGB[0]).return_value_one(),
  Polygon_class(polygons[0]).return_value_two(),
  Sides_class(shape_sides[0]).return_value_three(),

  Child_class(RGB[0],polygons[0],shape_sides[0]).return_value_one(),
  Child_class(RGB[0],polygons[0],shape_sides[0]).return_value_two(),
  Child_class(RGB[0],polygons[0],shape_sides[0]).return_value_three())

print(instance[0]+instance[4]+'The red',instance[5],'has',instance[6])  # non formatted string

print(instance[0]+instance[7]+'The red',instance[8],'has',instance[9])  # non formatted string

print(instance[0]+instance[10]+'The red',instance[11],'has',instance[12])  # non formatted string

print(instance[0]+instance[13]+'The red',instance[14],'has',instance[15])  # non formatted string

print(f'{instance[0]}{instance[4]}The red {instance[5]} has {instance[6]}')  # the new f' string format

print(f'{instance[0]}{instance[7]}The red {instance[8]} has {instance[9]}')  # the new f' string format

print(f'{instance[0]}{instance[10]}The red {instance[11]} has {instance[12]}')  # the new f' string format

print(f'{instance[0]}{instance[13]}The red {instance[14]} has {instance[15]}')  # the new f' string format

input('\nPress Enter to exit this program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Colour_class:

  '''My Colour_class'''  # documentation payload/description block

  __slots__ = ('colour',)  # __slots__ optimizes memory and performance

  def __init__(self,colour):  # two parameters

    self.colour = RGB[0]   # one implicit attribute property

  def return_value_one(self):  # one parameter

    return self.colour  # return implicit attribute property values

class Polygon_class(Colour_class):

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('polygon',)  # __slots__ optimizes memory and performance

  def __init__(self, polygon):  # two parameters

    self.polygon = polygons[0]  # one implicit attribute property

  def return_value_two(self):  # one parameter

    return self.polygon  # return implicit attribute property values

class Sides_class(Polygon_class):

  '''My Sides_class'''  # documentation payload/description block

  __slots__ = ('sides',)  # __slots__ optimizes memory and performance

  def __init__(self,sides):  # two parameters

    self.sides = shape_sides[0]  # one implicit attribute property

  def return_value_three(self):  # one parameter

    return self.sides  # return implicit attribute property values

class Child_class(Sides_class):

  '''My Child_class'''  # documentation payload/description block

  def __init__(self,colour, polygon,sides):  # four parameters

    Colour_class.__init__(self, colour)
    Polygon_class.__init__(self, polygon)
    Sides_class.__init__(self, sides)

    super().__init__(sides)

double_line_break = '\n\n'

instance = (
  getattr(Colour_class,'__doc__')+double_line_break,
  getattr(Polygon_class,'__doc__')+double_line_break,
  getattr(Sides_class,'__doc__')+double_line_break,
  getattr(Child_class,'__doc__')+double_line_break,

  getattr(Colour_class(''),'colour','Sorry! Attribute not found:'),
  getattr(Polygon_class(''),'polygon','Sorry! Attribute not found:'),
  getattr(Sides_class(''),'sides','Sorry! Attribute not found:'),

  getattr(Child_class('','',''),'colour','Sorry! Attribute not found:'),
  getattr(Child_class('','',''),'polygon','Sorry! Attribute not found:'),
  getattr(Child_class('','',''),'sides','Sorry! Attribute not found:'),

  Colour_class('').return_value_one(),
  Polygon_class('').return_value_two(),
  Sides_class('').return_value_three(),

  Child_class('','','').return_value_one(),
  Child_class('','','').return_value_two(),
  Child_class('','','').return_value_three())

print(instance[0]+instance[4]+'The red',instance[5],'has',instance[6])  # non formatted string

print(instance[0]+instance[7]+'The red',instance[8],'has',instance[9])  # non formatted string

print(instance[0]+instance[10]+'The red',instance[11],'has',instance[12])  # non formatted string

print(instance[0]+instance[13]+'The red',instance[14],'has',instance[15])  # non formatted string

print(f'{instance[0]}{instance[4]}The red {instance[5]} has {instance[6]}')  # the new f' string format

print(f'{instance[0]}{instance[7]}The red {instance[8]} has {instance[9]}')  # the new f' string format

print(f'{instance[0]}{instance[10]}The red {instance[11]} has {instance[12]}')  # the new f' string format

print(f'{instance[0]}{instance[13]}The red {instance[14]} has {instance[15]}')  # the new f' string format

input('\nPress Enter to exit this program example: ')

# I am almost a complete Walking Human Computer Science Research Laboratory Machine on Two Legs... 😁
