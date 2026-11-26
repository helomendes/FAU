import os.path
import random
import glob
import re
import json
import numpy as np
import matplotlib.pyplot as plt
import skimage

# In this exercise task you will implement an image generator. Generator objects in python are defined as having a next function.
# This next function returns the next generated object. In our case it returns the input of a neural network each time it gets called.
# This input consists of a batch of images and its corresponding labels.
class ImageGenerator:
    def __init__(self, file_path, label_path, batch_size, image_size, rotation=False, mirroring=False, shuffle=False):
        # Define all members of your generator class object as global members here.
        # These need to include:
        # the batch size
        # the image size
        # flags for different augmentations and whether the data should be shuffled for each epoch
        # Also depending on the size of your data-set you can consider loading all images into memory here already.
        # The labels are stored in json format and can be directly loaded as dictionary.
        # Note that the file names correspond to the dicts of the label dictionary.

        self.class_dict = {0: 'airplane', 1: 'automobile', 2: 'bird', 3: 'cat', 4: 'deer', 5: 'dog', 6: 'frog',
                           7: 'horse', 8: 'ship', 9: 'truck'}
        #TODO: implement constructor

        self.rotation = rotation
        self.mirroring = mirroring
        self.shuffle = shuffle

        if isinstance(file_path, str): self.file_path = file_path
        else: raise TypeError()

        self.image_list = glob.glob(f"{self.file_path}/*.npy")
        if self.shuffle:
            random.shuffle(self.image_list)
        else:
            self.image_list = sorted(self.image_list)

        self.image_total = len(self.image_list)

        if isinstance(label_path, str): self.label_path = label_path
        else: raise TypeError()

        with open(self.label_path, "r", encoding="utf-8") as label_json:
            self.label = json.load(label_json)

        if not isinstance(batch_size, int): raise TypeError()
        if batch_size > 0 : self.batch_size = batch_size
        else: raise ValueError()

        self.batches = self.image_total // self.batch_size
        self.batch_idx = 0

        self.image_size = image_size

        self.epoch = -1

    def next(self):
        # This function creates a batch of images and corresponding labels and returns them.
        # In this context a "batch" of images just means a bunch, say 10 images that are forwarded at once.
        # Note that your amount of total data might not be divisible without remainder with the batch_size.
        # Think about how to handle such cases
        #TODO: implement next method
        if self.batch_idx == 0:
            self.epoch += 1

        first_idx = self.batch_idx * self.batch_size
        second_idx = first_idx + self.batch_size

        if second_idx < self.image_total:
            batch = self.image_list[first_idx : second_idx]
            self.batch_idx += 1
        else:
            second_idx = self.batch_size - (self.image_total - first_idx)
            batch = self.image_list[first_idx :] + self.image_list[: second_idx]
            self.batch_idx = 0
            if self.shuffle: random.shuffle(self.image_list)

        loaded_imgs = [np.load(file_name) for file_name in batch]
        resized_imgs = [skimage.transform.resize(img, self.image_size) for img in loaded_imgs]
        augmented_imgs = [self.augment(img) for img in resized_imgs]

        dict_keys = [file_name.split('/')[-1].split('.')[0] for file_name in batch]
        img_labels = [self.label[key] for key in dict_keys]

        images = np.array(augmented_imgs)
        labels = np.array(img_labels)

        return images, labels

    def augment(self,img):
        # this function takes a single image as an input and performs a random transformation
        # (mirroring and/or rotation) on it and outputs the transformed image
        #TODO: implement augmentation function

        if self.mirroring:
            axis = np.random.choice([0, 1])
            if np.random.rand() < 0.5: img = np.flip(img, axis=axis)

        if self.rotation:
            angle = np.random.choice([1, 2, 3])
            if np.random.rand() < 0.5 : img = np.rot90(img, k=angle)

        return img

    def current_epoch(self):
        # return the current epoch number
        return self.epoch

    def class_name(self, x):
        # This function returns the class name for a specific input
        #TODO: implement class name function
        return self.class_dict[x]

    def show(self):
        # In order to verify that the generator creates batches as required, this functions calls next to get a
        # batch of images and labels and visualizes it.
        #TODO: implement show method

        batch = self.next()

        lines = int(np.floor(np.sqrt(self.batch_size)))
        columns = int(np.ceil(np.sqrt(self.batch_size)))

        fig = plt.figure()

        for idx in range(len(batch[0])):
            ax = fig.add_subplot(lines, columns, idx+1)
            ax.imshow(batch[0][idx])
            ax.set_title(f"{self.class_name(batch[1][idx])}")
            ax.axis("off")

        plt.tight_layout()
        plt.show()

