class Engine:
    def start(self):
        print("Engine is starting")


class Car:
    def __init__(self):
        self.engine = Engine()

    def drive(self):
        self.engine.start()
        print("Car is moving")


car = Car()
car.drive()



class Processor:
    def process(self):
        print("Processor is working")


class Computer:
    def __init__(self):
        self.processor = Processor()

    def run(self):
        self.processor.process()
        print("Computer is running")


computer = Computer()
computer.run()
