
# Create Healthy Smart Classes with Python. Volume two

# Note: it is imperative that you understand Python classes.
# You can find my other videos on how to create classes, called
# Easy Class Python Program Examples volume One, through
# volume Six. Also note: there is no handholding here; there
# are no comments that explain what's happening here, except
# for any side comments. However, my videos that deal with
# Python classes thoroughly explain what each and every Python
# class example does. These Python program examples are
# only two types of classes: explicit and implicit class types.
# Think of each Python program example as the same class act,
# that shows you how to think of the much smaller picture, until
# you see and understand the much bigger picture. Think of these
# Python program exercises as showing the same things, but
# through different ways of showing how the very same Python
# class program can do the exact same program, but it's just written
# differently is all. As you learn more and move onto the next
# example after the last example. You will have a much clearer
# understanding what's happening in the Python program.
# These Python Class program examples are meant to teach, while
# the learner also learns scaffolding and add more complexity
# to each and every Python class example from the last examples
# above and scaffolding in the next examples below. Let's use
# the Wax on, Wax off method approach as always, without
# any handholding this time.

# Created by Joseph C. Richardson, GitHub.com

# Are You Ready? Let's Go!!

# RGB colour variable with seven RGB escape code values, including index[0]:

RGB = (
  '\033[38;2;255;0;0m',  # index 0 = red
  '\033[38;2;255;255;0m',  # index 1 = yellow
  '\033[38;2;0;0;255m',  # index 2 = blue
  '\033[38;2;0;255;0m',  # index 3 = green
  '\033[38;2;255;0;255m',  # index 4 = pink
  '\033[38;2;0;255;255m',  # index 5 = cyan
  '\033[38;2;255;255;255m')  # index 6 = white

# The polygons variable with eighteen values, including index[0]:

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

# shape_sides variable with eighteen values, including index[0]:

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

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:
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

print(getattr(Polygon_class('','',''),'polygon','Sorry! Attribute not found:'))

print(getattr(Polygon_class('','',''),'sides','Sorry! Attribute not found:'))

print(getattr(Polygon_class('','',''),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:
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

print(getattr(Sides_class(shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:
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

print(getattr(Sides_class(''),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:

print(getattr(Child_class('','',''),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class('','',''),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:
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

print(getattr(Sides_class(shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:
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

print(getattr(Colour_class(''),'colour','Sorry! Attribute not found:'))
print(getattr(Polygon_class(''),'polygon','Sorry! Attribute not found:'))
print(getattr(Sides_class(''),'sides','Sorry! Attribute not found:'))

print(getattr(Sides_class(''),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:

print(getattr(Child_class('','',''),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class('','',''),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:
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

print(getattr(Sides_class(shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class(RGB[0],polygons[0],shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:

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

print(getattr(Sides_class(''),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:

print(getattr(Child_class('','',''),'colour','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'polygon','Sorry! Attribute not found:'))
print(getattr(Child_class('','',''),'sides','Sorry! Attribute not found:'))

print(getattr(Child_class('','',''),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:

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
# Type and execute/run each of these Python program examples, via
# double clicking the Python file. Save each Python file as any name
# you wish. Be sure to add the .py extension at the end of each Python
# file name.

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

input('\nPress Enter to exit this Python Idle program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Type and execute/run each of these Python program examples, via
# double clicking the Python file. Save each Python file as any name
# you wish. Be sure to add the .py extension at the end of each Python
# file name.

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

input('\nPress Enter to exit this Python Idle program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Type and execute/run each of these Python program examples, via
# double clicking the Python file. Save each Python file as any name
# you wish. Be sure to add the .py extension at the end of each Python
# file name.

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

input('\nPress Enter to exit this Python Idle program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Type and execute/run each of these Python program examples, via
# double clicking the Python file. Save each Python file as any name
# you wish. Be sure to add the .py extension at the end of each Python
# file name.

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

input('\nPress Enter to exit this Python Idle program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Type and execute/run each of these Python program examples, via
# double clicking the Python file. Save each Python file as any name
# you wish. Be sure to add the .py extension at the end of each Python
# file name.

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

input('\nPress Enter to exit this Python Idle program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Type and execute/run each of these Python program examples, via
# double clicking the Python file. Save each Python file as any name
# you wish. Be sure to add the .py extension at the end of each Python
# file name.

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

input('\nPress Enter to exit this Python Idle program example: ')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Tip: We can also create two Python files. One Python file can be created
# for variables and values only. The other Python file can be created to
# hold your main, executable Python program, without all the extra baggage
# of having to keep a long list of variable spaghetti within the main Python
# program file. Here is how we do this. First, create a folder on your desktop
# or wherever you wish to create a folder. Name the folder name any name
# you wish. Your created folder will hold BOTH Python files. Note: do not
# keep these two Python files in separate folders; they won't work if you
# do so. Also note: create file names with an underscore _ if you are creating
# names like, My_Variables. Do not leave out the underscore _ at all. Do not
# create the file name as 'My Variables' with a space in between. You must
# invoke the underscore _, via pressing Shift+Minus - key to create the
# underscore _ symbol.

# In the main, executable Python program file, use Python's import module:

# import RGB
# import polygons
# import shape_sides

# We can also import the entire Python program file like this, via invoking
# the asterisk *

# from My_Variables import*. This tells Python to import the entire Python
# program file. You must type the prefix word: 'from'. Keep that in mind.

# from My_Variables import*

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
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Note: this is a demonstration example only, just to show how the prefix
# word 'from' is initiated, along with the 'import* asterisk is handled in
# Python to be able to import everything 'from' the  My_Variables Python
# program file and into the main, executable Python program file.

from My_Variables import*

class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = colour  # three explicit attribute properties
    self.polygon = polygon
    self.sides = sides

print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Note: this is a demonstration example only, just to show how the prefix
# word 'import' is initiated, along with the Python file name: 'My_Variables'
# is handled in Python. If you have a lot of variables from another Python
# program file, but you only want to import one set of variables only, then
# you can simply type the prefix word 'import', and then the name of whatever
# you have within the 'My_Variables' Python program file example. We can
# also import def functions into the main Python program as well. Not shown
# here. Simply type the name of your def function only, without the word 'def'.
# And also, if a name like 'my_function' is what you want to call it, for example.
# You must invoke the underscore _ character as well. No spaces in between
# words or letters. Note: def functions do not allow for spaces in between words
# or letters by fix default. You must invoke the underscore _ character just as
# we did with our 'My_Variables' example above. Note: If you intend on creating
# a Python file with the name: my variables. That's fine. But you won't be able
# to import the file into your main Python program. So do keep this in mind.
# For Python files you want to import from your other files. You must always
# name the importing file as my_variables. If you use a single word, such as
# Dog for a file name, then you do not need any underscores. In short, all variable
# names in general must invoke the underscore _ character if more than one
# word used. This: 'MyVariables', or this better looking name: 'My_Variables'.
# Take your pick.

import RGB
import polygons
import shape_sides

class Polygon_class:

  '''My Polygon_class'''  # documentation payload/description block

  __slots__ = ('colour','polygon','sides')  # __slots__ optimizes memory and performance

  def __init__(self,colour,polygon,sides):  # four parameters

    self.colour = colour  # three explicit attribute properties
    self.polygon = polygon
    self.sides = sides

print(getattr(Polygon_class,'__doc__'))  # My Polygon_class docstring

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'colour','Sorry! Attribute not found:'))

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'polygon','Sorry! Attribute not found:'))

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'sides','Sorry! Attribute not found:'))

print(getattr(Polygon_class(RGB[0],polygons[0],shape_sides[0]),'side','Sorry! Attribute not found:'))  # Sorry! Attribute not found:
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Well folks. I had reached my limit! All my Python videos, I created are
# a constant progression of my own understanding of Python, since my
# ninth year into it on Christmas day, 2017. That was the year my friend
# Brian introduced me to the little Cozmo robot, when Anki launched it.
# That was such a surprise seeing this little robot. I couldn't wait to
# reverse engineer it. However, I didn't have it for very long. To make
# this part of the story short. That robot became a cellphone sham,
# that demanded constant updates, via cellphone only, until a brand
# new Cellphone was needed. My first Cozmo broke in a month. I got
# the replacement, only for the last cellphone update that betrayed me.
# Six months later, I just forced myself to stay with programming with
# Object Oriented Programming learning this time; I am not new to
# computer programming by all means. I started way back in the summer
# of 1986 on an Atari 130XE. I then moved onto the Commodore 128
# computer in 1988. What a Beast that was back in the day! Since nine
# years of Object Oriented programming, everything you see in my Python
# videos from the past to the present day, are my footprints into my own
# understanding of Object Oriented programming in general; I had never
# done C, C++ at all. So I didn't know what Object Oriented anything was.
# In my day, programming was done much differently. We didn't have to
# create def functions to create subroutines, such as in Python. It took me
# a good year to start to even grasp this crazy looking programming jargon.
# There were no line numbers and a lot of videos just confused me more
# and more. Yet, because I stayed and played the Python game, I had
# mastered the Robomaster S1, since the summer of 2020. I had been
# learning breadboard electronics on a Raspberry Pi 4, since early January,
# 2022 just after that new year. Whatever I have learned in Python, thus
# far, I offer it all back to those who seek to learn Python. However, I only
# write manuals on how to program with Python. Yet I make all my examples
# teach others, the way I had to teach myself. I show steps to the much bigger
# steps. I do not jump around in any of my topics. I want others to be encouraged
# to get into computer programming. I make all my examples engage with the
# learner; they can learn the How and the Why, with my Python manuals in video
# format. Programming books back in the day used such high teaching quality,
# I demonstrate all throughout my Python videos. For those who seek Python,
# please give me a chance to help launch you into the stars, and beyond...

# Because a Great Programmer always starts with a Great Programmer's Manual.
# The company, Commodore used that slogan in their Commodore 128 Manual.
# So, I'm borrowing that slogan to honour that company for giving me a launchpad
# that once launched me into the stars and beyond, since 1988. My future goal with
# computer programming will be 'C'. I want to go as close to the bare metal as I can.
# Python is a derivative of the C language. On Christmas day, 2027 will be my tenth,
# solid year into deep, dedicated Python skills. I will now focus point the rest of
# my Python days into breadboard electronics, since transitioning into such back
# in January, 2022. By the time I reach seventy, I hope to become a self made
# computer scientist, who had contributed research to the field in return. That's
# my goal. This research can become your gateway into computer programming
# in general. I offer a huge launchpad of Pure Python, with no bloat. No easy
# to use libraries to import, except those which need to be imported to make
# sockets work. My Raspberry Pi 4 needs to import GPIO to work in Python.

# I now pass down my complete understanding of Python programming onto others
# abound. No strings attached! No games to play! No subscriptions required! And no
# Catch 22!! This knowledge is as free to all as that of the Fresh Air, we need to breathe.
# I won't sell knowledge that I had attained freely; I had to work hard to learn it all. But
# I won't sell something that shouldn't ever be sold. Knowledge is survival! It must
# remain free! It must remain free to everyone on this Earth, in order to survive as a
# whole. If we continue to exploit, via sell knowledge at outlandish costs of any
# kind onto others abound. We won't survive as a species for very much longer...

# Yours truly, Joseph C. Richardson

# I am almost a complete Walking Human Computer Science Research Laboratory Machine on Two Legs... 😁
