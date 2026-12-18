# python3 Basics/var/var_scope.py
#
# Variable scope decides where a name can be accessed or assigned.
# A module-level variable is global: it is visible throughout the module.
# A variable assigned inside a function is local: it exists only in that call.

a = 10  # Global variable: belongs to the module scope.
print(id(a))

def sayy():
  # This function has no local `a`, so it reads the global `a`.
  print("in sayy() a =",a)

def say():
  a = 15  # Local variable: shadows the global `a` inside this function.
  # b = 8  # An uncommented `b` would also be local to this function.
  print("in say() a =",a)

def sayyy():
  global a  # From this point, `a` means the module/global variable.
  a = 15  # This assignment changes the global `a`, not a local `a`.
  # b = 8  # Without `global b`, `b` would remain local to this function.
  print("in say() a =",a)

def global_ex():
  a = 9  # Local `a`; it does not change the global `a`.
  x = globals()['a']  # `globals()` explicitly returns the global namespace.
  print(id(a))
  print("in func a =",a)

  globals()['a'] = 15  # This directly changes the global `a`.

sayy()
say()
# global_ex()  # Changes global `a` to 15 through the global namespace.
# sayyy()     # Changes global `a` to 15 using the `global` keyword.


print("outside a =",a)
# print(b)  # NameError: `b` is local to `say()` and not visible outside it.