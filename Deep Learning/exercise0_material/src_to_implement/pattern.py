import numpy as np
import matplotlib.pyplot as plt

class Checker:
    def __init__(self, resolution: int, tile_size: int):
        # resulotion defines the number of pixels in each dimension
        if not isinstance(resolution, int) or not isinstance(tile_size, int):
            raise TypeError("Error: resolution and tile_size must be integers")
        if tile_size <= 0:
            raise ValueError(f"Error: tile_size must be greater than 0. Received: {tile_size}")
        if resolution % (2*tile_size):
            raise ValueError("Error: resolution must be dividible by 2 x tile_size")
        self.resolution = resolution
        # tile_size defines the number of pixel an individual tile has in each dimension
        self.tile_size = tile_size
        self.output = None

    def draw(self):
        black_tile = np.zeros((self.tile_size, self.tile_size))
        white_tile = np.ones((self.tile_size, self.tile_size))

        black_white = np.concatenate((black_tile, white_tile), axis = 0)
        white_black = np.concatenate((white_tile, black_tile), axis = 0)

        smallest_unit = np.concatenate((black_white, white_black), axis = 1)

        tiles_per_dimension = self.resolution // self.tile_size
        smallest_unit_per_dimension = tiles_per_dimension // 2

        first_two_row = np.tile(smallest_unit, smallest_unit_per_dimension)
        first_two_column = first_two_row.T

        complete_checker = np.tile(first_two_column, smallest_unit_per_dimension)
        self.output = complete_checker

        return self.output.copy()

    def show(self):
        if self.output is None:
            raise ValueError("Error: the checker was not draw correctly")
        plt.imshow(self.output, cmap="gray")
        plt.axis("off")
        plt.show()

class Circle:
    def __init__(self, resolution: int, radius: int, position: tuple):
        self.resolution = resolution
        self.radius = radius
        self.position = position
        self.output = None

    def draw(self):
        black_square = np.arange(self.resolution)

        X, Y = np.meshgrid(black_square, black_square)

        X_radius = X - self.position[0]
        Y_radius = Y - self.position[1]

        circle = np.sqrt(X_radius**2 + Y_radius**2) <= self.radius
        self.output = circle

        return self.output.copy()

    def show(self):
        if self.output is None:
            raise ValueError("Error: the checker was not draw correctly")
        plt.imshow(self.output, cmap="gray")
        plt.axis("off")
        plt.show()

class Spectrum:
    def __init__(self, resolution: int):
        self.resolution = resolution
        self.output = None

    def draw(self):
        canvas = np.linspace(0, 1, self.resolution)

        X, Y = np.meshgrid(canvas, canvas)
        B = 1-X
        G = Y
        R = X

        spectrum = np.stack([R, G, B], axis=2)
        print(spectrum.shape)
        self.output = spectrum

        return self.output.copy()

    def show(self):
        if self.output is None:
            raise ValueError("Error: the checker was not draw correctly")
        plt.imshow(self.output)
        plt.axis("off")
        plt.show()
