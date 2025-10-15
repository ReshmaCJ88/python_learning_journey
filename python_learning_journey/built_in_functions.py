def run():
    # === abs() ===
    print("\n  abs(-5) ->", abs(-5))

    # === all() ===
    checks = [x > 0 for x in [1, 2, 3, 0]]
    print("all([x > 0 for x in [1, 2, 3, 0]]) -> all positive?", all(checks))

    # === any() ===
    print("\n  any([False, True, False]) ->", any([False, True, False]))

    # === ascii() ===
    print("\n  ascii('ñ') ->", ascii('ñ'))

    # === bin() ===
    print("\n  bin(10) ->", bin(10))

    # === bool() ===
    print("\n  bool(0) ->", bool(0))

    # === breakpoint() ===
    # breakpoint()  # Uncomment to enter debugger

    # === bytearray() ===
    print("\n  bytearray(b'abc') ->", bytearray(b'abc'))

    # === bytes() ===
    print("\n  bytes([65, 66, 67]) ->", bytes([65, 66, 67]))

    # === callable() ===
    print("\n  callable(len) ->", callable(len))

    # === chr() ===
    print("\n  chr(65) ->", chr(65))

    # === classmethod() ===
    class MyClass:
        @classmethod
        def greet(cls):
            return f"Hello from {cls.__name__}"

    print("\n  MyClass.greet() ->", MyClass.greet())

    # === compile() ===
    code = compile('print(\"Hello Compile\")', '', 'exec')
    exec(code)

    # === complex() ===
    print("\n  complex(2, 3) ->", complex(2, 3))

    # === delattr() ===
    class Example:
        def __init__(self):
            self.x = 10  # instance attribute

    e = Example()
    delattr(e, 'x')
    print("\n  delattr() executed successfully")

    # === dict() ===
    print("\n  dict(a=1, b=2) ->", dict(a=1, b=2))

    # === dir() ===
    print("\n  dir([]) ->", dir([])[:5], "...")

    # === divmod() ===
    print("\n  divmod(7, 3) ->", divmod(7, 3))

    # === enumerate() ===
    fruits = ["apple", "banana", "cherry"]
    for i, fruit in enumerate(fruits, 1):
        print(f"enumerate() -> #{i}: {fruit}")

    # === eval() ===
    print("\n  eval('2+3') ->", eval('2+3'))

    # === exec() ===
    scope = {}
    exec("x = 42", scope)
    print("\n  exec created variable x ->", scope["x"])

    # === filter() ===
    print("\n  list(filter(lambda x: x>2, [1,2,3,4])) ->", list(filter(lambda x: x > 2, [1, 2, 3, 4])))

    # === float() ===
    print("\n  float('3.14') ->", float('3.14'))

    # === format() ===
    print("\n  format(2.345, '0.2f') ->", format(2.345, '0.2f'))

    # === frozenset() ===
    print("\n  frozenset([1,2,3]) ->", frozenset([1, 2, 3]))

    # === getattr() ===
    class A:
        y = 10

    a = A()
    print("\n  getattr(a, 'y') ->", getattr(a, 'y'))

    # === globals() ===
    print("\n  globals() contains keys like ->", list(globals().keys())[:5])

    # === hasattr() ===
    print("\n  hasattr(a, 'y') ->", hasattr(a, 'y'))

    # === hash() ===
    print("\n  hash('hello') ->", hash('hello'))

    # === help() ===
    # help(str)  # Uncomment to open help

    # === hex() ===
    print("\n  hex(255) ->", hex(255))

    # === id() ===
    print("\n  id(5) ->", id(5))

    # === input() ===
    # name = input("Enter your name: ")
    # print("\n  Hello", name)

    # === int() ===
    print("\n  int('10') ->", int('10'))

    # === isinstance() ===
    print("\n  isinstance(5, int) ->", isinstance(5, int))

    # === issubclass() ===
    print("\n  issubclass(bool, int) ->", issubclass(bool, int))

    # === iter() ===
    it = iter([1, 2, 3])
    print("\n  next(iter([1,2,3])) ->", next(it))

    # === len() ===
    print("\n  len('hello') ->", len('hello'))

    # === list() ===
    print("\n  list((1,2,3)) ->", list((1, 2, 3)))

    # === locals() ===
    def test_locals():
        a = 1
        b = 2
        print('\n locals() ->', locals())

    test_locals()

    # === map() ===
    print("\n  list(map(str, [1,2,3])) ->", list(map(str, [1, 2, 3])))

    # === max() ===
    print("\n  max([1,5,3]) ->", max([1, 5, 3]))

    # === memoryview() ===
    print("\n  memoryview(b'abc')[0] ->", memoryview(b'abc')[0])

    # === min() ===
    print("\n  min([1,5,3]) ->", min([1, 5, 3]))

    # === next() ===
    it = iter([10, 20])
    print("\n  next(it) ->", next(it))

    # === object() ===
    print("\n  object() ->", object())

    # === oct() ===
    print("\n  oct(8) ->", oct(8))

    # === open() ===
    # f = open('test.txt', 'w'); f.write('Hi'); f.close(); print('open() wrote file.')

    # === ord() ===
    print("\n  ord('A') ->", ord('A'))

    # === pow() ===
    print("\n  pow(2, 3) ->", pow(2, 3))

    # === print() ===
    print("\n  print('Hello World') ->", "Hello World")

    # === property() ===
    class Person:
        def __init__(self, name):
            self._name = name

        @property
        def name(self):
            return self._name

    p = Person("Alice")
    print("\n  property ->", p.name)

    # === range() ===
    print("\n  list(range(3)) ->", list(range(3)))

    # === repr() ===
    print("\n  repr('abc') ->", repr('abc'))

    # === reversed() ===
    print("\n  list(reversed([1,2,3])) ->", list(reversed([1, 2, 3])))

    # === round() ===
    print("\n  round(2.345, 2) ->", round(2.345, 2))

    # === set() ===
    print("\n  set([1,2,1]) ->", set([1, 2, 1]))

    # === setattr() ===
    setattr(a, 'z', 99)
    print("\n  setattr(a,'z',99) ->", a.z)

    # === slice() ===
    s = slice(1, 5, 2)
    print("\n  range(10)[s] ->", range(10)[s])

    # === sorted() ===
    print("\n  sorted([3,1,2]) ->", sorted([3, 1, 2]))

    # === staticmethod() ===
    class StaticDemo:
        @staticmethod
        def add(a, b):
            return a + b

    print("\n  StaticDemo.add(2,3) ->", StaticDemo.add(2, 3))

    # === str() ===
    print("\n  str(123) ->", str(123))

    # === sum() ===
    print("\n  sum([1,2,3]) ->", sum([1, 2, 3]))

    # === super() ===
    class Parent:
        def greet(self): return "Hello from Parent"

    class Child(Parent):
        def greet(self): return super().greet() + " & Child"

    print("\n  Child().greet() ->", Child().greet())

    # === tuple() ===
    print("\n  tuple([1,2]) ->", tuple([1, 2]))

    # === type() ===
    print("\n  type(5) ->", type(5))

    # === vars() ===
    print("\n  vars(a) ->", vars(a))

    # === zip() ===
    print("\n  list(zip([1,2],[3,4])) ->", list(zip([1, 2], [3, 4])))

    # === __import__() ===
    math = __import__('math')
    print("\n  __import__('math').sqrt(16) ->", math.sqrt(16))
