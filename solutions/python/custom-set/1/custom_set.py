class CustomSet:
    def __init__(self, elements=[]):
        self.elements = []
        if elements is not None:
            for element in elements:
                self.add(element)
        pass

    def isempty(self):
        return len(self.elements) == 0
        pass

    def __contains__(self, element):
        return element in self.elements
        pass

    def issubset(self, other):
        return all(element in other for element in self.elements)
        pass

    def isdisjoint(self, other):
        return not any(element in other for element in self.elements)
        pass

    def __eq__(self, other):
        if not isinstance(other, CustomSet):
            return False
        return len(self.elements) == len(other.elements) and self.issubset(other)
        pass

    def add(self, element):
        if element not in self.elements:
            self.elements.append(element)
        pass

    def intersection(self, other):
        common_elements = [element for element in self.elements if element in other]
        return CustomSet(common_elements)
        pass

    def __sub__(self, other):
        difference_elements = [element for element in self.elements if element not in other]
        return CustomSet(difference_elements)
        pass

    def __add__(self, other):
        union_set = CustomSet(self.elements)
        for element in other.elements:
            union_set.add(element)
        return union_set
        pass
