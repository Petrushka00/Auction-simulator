class UpperAttrMeta(type):
    def __new__(cls, name, bases, attrs):
        uppercase_attrs = {}
        for attr_name, attr_value in attrs.items():
            if not attr_name.startswith("__"):
                uppercase_attrs[attr_name.upper()] = attr_value
            else:
                uppercase_attrs[attr_name] = attr_value
        return super().__new__(cls, name, bases, uppercase_attrs)

class Myclass(metaclass = UpperAttrMeta):
    attr1 = "value1"
    attr2 = "value2"

print(hasattr(Myclass, "ATTR1"))
print(hasattr(Myclass, "attr2"))


