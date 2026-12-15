
# Create Healthy Smart Classes with Python.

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

class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):   # four parameters

    self.arg1 = arg1  # three explicit attribute properties
    self.arg2 = arg2
    self.arg3 = arg3

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').arg1)

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('argument1','argument2','argument3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.argument1 = arg1  # three explicit attribute properties
    self.argument2 = arg2
    self.argument3 = arg3

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').argument1)

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'argument1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'argument4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = 'implicit attribute one'  # three implicit attribute properties
    self.arg2 = 'implicit attribute two'
    self.arg3 = 'implicit attribute three'

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('','','').arg1)

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = arg1  # three explicit attribute properties
    self.arg2 = arg2
    self.arg3 = arg3

  def return_function(self):

    return (
      self.arg1,  # return attribute properties
      self.arg2,
      self.arg3)

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').arg1)

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').return_function()[0])

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))

# Use a different variable name if you like. For example:

# argument1 = arg1

class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('argument1','argument2','argument3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.argument1 = arg1  # three explicit attribute properties
    self.argument2 = arg2
    self.argument3 = arg3

  def return_function(self):

    return (
      self.argument1,  # return explicit attribute property values
      self.argument2,
      self.argument3)

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').argument1)

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').return_function()[0])

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = 'implicit attribute one'  # three implicit attribute properties
    self.arg2 = 'implicit attribute two'
    self.arg3 = 'implicit attribute three'

  def return_function(self):

    return (
      self.arg1,  # return implicit attribute property values
      self.arg2,
      self.arg3)

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('','','').arg1)

print(Implicit_attribute_properties('','','').return_function()[0])

print(getattr(Implicit_attribute_properties('','',''),'arg1','Sorry! Attribute not found:'))

print(getattr(Implicit_attribute_properties('','',''),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = arg1  # three explicit attribute properties
    self.arg2 = arg2
    self.arg3 = arg3

  def return_function(self):

    return (
      self.arg1,  # return explicit attribute property values
      self.arg2,
      self.arg3,
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').arg1)

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').return_function()[3])

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = arg1  # three explicit attribute properties
    self.arg2 = arg2
    self.arg3 = arg3

  def return_function(self):

    return (
      f'I returned {self.arg1}',  # the new f' string formats
      f'I returned {self.arg2}',
      f'I returned {self.arg3}',
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').arg1)

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').return_function()[3])

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = 'implicit attribute one'  # three implicit attribute properties
    self.arg2 = 'implicit attribute two'
    self.arg3 = 'implicit attribute three'

  def return_function(self):

    return (
      f'I returned {self.arg1}',  # the new f' string formats
      f'I returned {self.arg2}',
      f'I returned {self.arg3}',
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('','','').arg1)

print(Implicit_attribute_properties('','','').return_function()[3])

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = arg1  # three explicit attribute properties
    self.arg2 = arg2
    self.arg3 = arg3

  def return_function(self):

    return (
      'I returned {}'.format(self.arg1),  # old formatted strings
      'I returned {}'.format(self.arg2),
      'I returned {}'.format(self.arg3),
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').arg1)

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').return_function()[3])

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = 'implicit attribute one'  # three implicit attribute properties
    self.arg2 = 'implicit attribute two'
    self.arg3 = 'implicit attribute three'

  def return_function(self):

    return (
      'I returned {}'.format(self.arg1),  # old formatted strings
      'I returned {}'.format(self.arg2),
      'I returned {}'.format(self.arg3),
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('','','').arg1)

print(Implicit_attribute_properties('','','').return_function()[3])

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = arg1  # three explicit attribute properties
    self.arg2 = arg2
    self.arg3 = arg3

  def return_function(self):

    return (
      'I returned '+self.arg1,  # non formatted strings
      'I returned '+self.arg2,
      'I returned '+self.arg3,
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').arg1)

print(Explicit_attribute_properties(
  'explicit attribute one','explicit attribute two','explicit attribute three').return_function()[3])

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3):  # four parameters

    self.arg1 = 'implicit attribute one'  # three implicit attribute properties
    self.arg2 = 'implicit attribute two'
    self.arg3 = 'implicit attribute three'

  def return_function(self):

    return (
      'I returned '+self.arg1,  # non formatted strings
      'I returned '+self.arg2,
      'I returned '+self.arg3,
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('','','').arg1)

print(Implicit_attribute_properties('','','').return_function()[3])

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3'),'arg1','Sorry! Attribute not found:'))

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3'),'arg4','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3','arg4')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3,arg4):  # five parameters

    self.arg1 = arg1  # four explicit attribute properties
    self.arg2 = arg2
    self.arg3 = arg3
    self.arg4 = arg4

  def return_function(self):

    return (
      self.arg1,  # return explicit attribute property values
      self.arg2,
      self.arg3,
      self.arg4,
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(7+3,7-3,7*3,49/7).arg1)

print(Explicit_attribute_properties(7+3,7-3,7*3,49/7).return_function()[0])

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg5','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3','arg4')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3,arg4):  # five parameters

    self.arg1 = 7+3  # four implicit attribute properties
    self.arg2 = 7-3
    self.arg3 = 7*3
    self.arg4 = 49/7

  def return_function(self):

    return (
      self.arg1,  # return implicit attribute property values
      self.arg2,
      self.arg3,
      self.arg4,
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('','','','').arg1)

print(Implicit_attribute_properties('','','','').return_function()[0])

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg1','Sorry! Attribute not found:'))

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg5','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Explicit_attribute_properties:

  '''explicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3','arg4')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3,arg4):  # five parameters

    self.arg1 = arg1  # four explicit attribute properties
    self.arg2 = arg2
    self.arg3 = arg3
    self.arg4 = arg4

  def return_function(self):

    return (
      self.arg1,  # return explicit attribute property values
      self.arg2,
      self.arg3,
      self.arg4,
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Explicit_attribute_properties,'__doc__'))

print(Explicit_attribute_properties(
  'Answer is: '+str(7+3),'Answer is: '+str(7-3),'Answer is: '+str(7*3),'Answer is: '+str(49/7)).arg1)

# Invoke the new f' string format for easier string concatenation with mixed text and numbers

print(Explicit_attribute_properties(
  f'Answer is: {str(7+3)}',f'Answer is: {str(7-3)}',f'Answer is: {str(7*3)}',f'Answer is: {str(49/7)}').arg1)

print(Explicit_attribute_properties(7+3,7-3,7*3,49/7).return_function()[0])

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg1','Sorry! Attribute not found:'))

print(getattr(Explicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg5','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3','arg4')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3,arg4):  # five parameters

    self.arg1 = 'Answer is: '+str(7+3)  # four implicit attribute properties
    self.arg2 = 'Answer is: '+str(7-3)
    self.arg3 = 'Answer is: '+str(7*3)
    self.arg4 = 'Answer is: '+str(49/7)

  def return_function(self):

    return (
      self.arg1,  # return implicit attribute property values
      self.arg2,
      self.arg3,
      self.arg4,
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('','','','').arg1)

print(Implicit_attribute_properties('','','','').return_function()[0])

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg1','Sorry! Attribute not found:'))

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg5','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg1','arg2','arg3','arg4')  # __slots__ optimizes memory and performance

  def __init__(self,arg1,arg2,arg3,arg4):  # five parameters

    self.arg1 = f'Answer is: {str(7+3)}'  # four implicit attribute properties
    self.arg2 = f'Answer is: {str(7-3)}'
    self.arg3 = f'Answer is: {str(7*3)}'
    self.arg4 = f'Answer is: {str(49/7)}'

  def return_function(self):

    return (
      self.arg1,  # return implicit attribute property values
      self.arg2,
      self.arg3,
      self.arg4,
      'You can also return text string arguments.')  # return attribute property values and text strings

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('','','','').arg1)

print(Implicit_attribute_properties('','','','').return_function()[0])

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg1','Sorry! Attribute not found:'))

print(getattr(Implicit_attribute_properties(
  'arg1','arg2','arg3','arg4'),'arg5','Sorry! Attribute not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Implicit class attribute properties are a practical way of invoking just
# one implicit attribute property.

class Implicit_attribute_properties:

  '''implicit attribute properties'''  # documentation payload/description block

  __slots__ = ('arg',)  # __slots__ optimizes memory and performance

  def __init__(self,arg):  # two parameters

    self.arg = (
      'implicit attribute value1',
      'implicit attribute value2',
      'implicit attribute value3') # one implicit attribute property tuple

  def return_function(self):

    return f'I returned {self.arg[0]}'  # return implicit attribute property tuple values

print(getattr(Implicit_attribute_properties,'__doc__'))

print(Implicit_attribute_properties('').arg[0])

print(Implicit_attribute_properties('').return_function())
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Speed up tedious programming time with my automated tuple, list
# and dictionary helper Python programs. Let Python do all the legwork
# for you, while you no longer need to do all that redundant, manual
# work with commas, quote marks and colons alike.

# Note: you must create an empty list [] for both the tuple helper and
# the list helper Python programs; you cannot start off with an empty
# tuple (). Tuples are immutable and cannot be changed or modified,
# whereas lists [] are mutable and can be changed or modified.

empty_list = []  # create an empty list

while True:
  message = input('Type your tuple of values here: ')

  if message in ('q','Q'):break  # lowercase/uppercase characters for Caps Lock and shift keys

  empty_list.append(message)  # add new values to the empty_list

convert_to_set = set(empty_list)  # cast to a set to get rid of duplicate values

convert_to_list = list(convert_to_set)  # cast to a mutable list

convert_to_list.sort()  # sort the converted list

convert_to_tuple = tuple(convert_to_list)  # cast to a sorted immutable tuple

print('\nYou have',len(convert_to_tuple),'tuple values:',convert_to_tuple)  # assure accurate tuple value counts

print('\nCopy and paste your automated tuple into your Python program.')  # copy and paste message text

print('\nmy_tuple_helper =',convert_to_tuple)  # automated sorted tuple output

print('\nprint(my_tuple_helper[0])')  # print(my_tuple_helper[0])  # index [0] default
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Speed up tedious programming time with my automated tuple, list
# and dictionary helper Python programs. Let Python do all the legwork
# for you, while you no longer need to do all that redundant, manual
# work with commas, quote marks and colons alike.

# Note: you must create an empty list [] for both the tuple helper and
# the list helper Python programs; you cannot start off with an empty
# tuple (). Tuples are immutable and cannot be changed or modified,
# whereas lists [] are mutable and can be changed or modified.

empty_list = []  # create an empty list

while True:
  message = input('Type your list of values here: ')

  if message in ('q','Q'):break  # lowercase/uppercase characters for Caps Lock and shift keys

  empty_list.append(message)  # add new values to the empty_list

convert_to_set = set(empty_list)  # cast to a set to get rid of duplicate values

convert_to_list = list(convert_to_set)  # cast to a mutable list

convert_to_list.sort()  # sort the converted list

print('\nYou have',len(convert_to_list),'list values:',convert_to_list)  # assure accurate list value counts

print('\nCopy and paste your automated list into your Python program.')  # copy and paste message text

print('\nmy_list_helper =',convert_to_list)  # automated sorted list output

print('\nprint(my_list_helper[0])')  # print(my_list_helper[0])  # index [0] default
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Speed up tedious programming time with my automated tuple, list
# and dictionary helper Python programs. Let Python do all the legwork
# for you, while you no longer need to do all that redundant, manual
# work with commas, quote marks and colons alike.

# Note: you must create an empty dictionary {} for the dictionary helper
# Python program

empty_dictionary = {}  # create an empty dictionary

while True:
  user_input_key = input('Type your dictionary keys here: ')  # user_input keys

  if user_input_key in ('q','Q'):break  # lowercase/uppercase characters for Caps Lock and shift keys

  user_input_value = input('Type your dictionary values here: ')  # user_input values

  if user_input_value in ('q','Q'):break  # lowercase/uppercase characters for Caps Lock and shift keys

# add new keys and value pairs to dictionaries

  empty_dictionary.update({user_input_key:user_input_value})

print(
  '\nYou have',len(empty_dictionary.keys()),'dictionary keys:',  # assure accurate key counts
  '\nYou have',len(empty_dictionary.values()),'dictionary values:')  # assure accurate value counts

print('\nCopy and paste your automated dictionary into your Python program.')  # copy and paste message text

print('\nmy_dictionary_helper =',empty_dictionary)  # automated dictionary output

print(
  "\nprint(my_dictionary_helper.get('get a key','key not found:'))")  # print(my_dictionary_helper.get('get a key','key not found:'))
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Tip: Create just one print() function that can hold an entire essay.
# Invoke just three double """ or three single ''' quote marks at the
# beginning of the print() function text string and at the end of the
# print() function text string.

print('''Science is not just for smart people from a university. Science can and often
does happen for anyone. All you really need is a bit of imagination and a whole
lot of trial and error. Anyone can achieve anything they so wish. All you have to
do is believe in yourself, while you make all kinds of mistakes along the way.
Sooner or later, what doesn't work now will eventually work out, when you least
expect it. Science and discovery is all about trial and error. So don't become
discouraged when something won't work out right. Give it some time, before you
know it, you will start to see the sparks fly...

And as far as mistakes go, you are going to be in for quite the wild ride and a rude
awakening if you think that you can stave them. Yet, always remember that mistakes
are simply hidden teachers in discrete disguise; if you don't make mistakes, you
won't learn. If you find you are making too many mistakes, walk away from the forest
to see the trees. Don't give up! Take a Break instead! You will see them trees and
when you do, the sparks will start to fly...''')

# Create a variable name for the print() function instead.

essay = '''Science is not just for smart people from a university. Science can and often
does happen for anyone. All you really need is a bit of imagination and a whole
lot of trial and error. Anyone can achieve anything they so wish. All you have to
do is believe in yourself, while you make all kinds of mistakes along the way.
Sooner or later, what doesn't work now will eventually work out, when you least
expect it. Science and discovery is all about trial and error. So don't become
discouraged when something won't work out right. Give it some time, before you
know it, you will start to see the sparks fly...

And as far as mistakes go, you are going to be in for quite the wild ride and a rude
awakening if you think that you can stave them. Yet, always remember that mistakes
are simply hidden teachers in discrete disguise; if you don't make mistakes, you
won't learn. If you find you are making too many mistakes, walk away from the forest
to see the trees. Don't give up! Take a Break instead! You will see them trees and
when you do, the sparks will start to fly...'''

print(essay)

# I am almost a complete Walking Human Computer Science Research Laboratory Machine on Two Legs... 😁
