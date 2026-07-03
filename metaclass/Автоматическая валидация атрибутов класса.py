class TypeValidatorMeta(type):
    def __new__(cls, name, bases, attrs):
        end_type = {}
        for attr_name,attr_value in attrs.item():
            if attr_name.endswith("_type"):
                for