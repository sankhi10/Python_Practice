class ObjectCounter:
    num_instances = 0
    def __init__(self):
        ObjectCounter.num_instances += 1


one = ObjectCounter()
one