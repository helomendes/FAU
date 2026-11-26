from pattern import Checker
from pattern import Circle
from pattern import Spectrum
from generator import ImageGenerator

def main():
    #checker = Checker(64, 8)
    #checker.draw()
    #checker.show()

    # circle = Circle(10, 2, (3,3))
    # circle.draw()
    # circle.show()

    # spectrum = Spectrum(10)
    # spectrum.draw()
    # spectrum.show()

    generator = ImageGenerator(file_path='./exercise_data/', label_path='./Labels.json', batch_size = 12, image_size = [32,32,3])
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()
    generator.next()

if __name__=="__main__":
    main()
