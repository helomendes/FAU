import os
import glob
import scipy.io
import argparse

class Data:
    def __init__(self):
        self.participants = 0
        self.intensities = set()

    def get_data(self):
        parser = argparse.ArgumentParser()
        parser.add_argument(
            "--data",
            "-d",
            help="Directory for the experimental data",
            required=True
        )

        args = parser.parse_args()
        self.data = os.path.abspath(args.data)

    def structure_data(self):
        files = sorted(glob.glob(f"{self.data}/*"))

        structured_data = {}

        for file in files:
            if os.path.isdir(file):
                structured_data[self.participants] = {}
                for member in glob.glob(f"{file}/*"):
                    if os.path.isdir(member):
                        if "arm" in member:
                            structured_data[self.participants]["wrist"] = member
                        elif "leg" in member:
                            structured_data[self.participants]["ankle"] = member
                self.participants += 1

            elif "gram" in file:
                if "wrist" in file:
                    structured_data["wrist"] = file
                elif "ankle" in file:
                    structured_data["ankle"] = file

        self.data = structured_data.copy()

    def _index_joint(self, joint):
        index = {}
        moves = set()

        for participant in range(self.participants):
            trials = index.setdefault(participant, {})

            for path in sorted(glob.glob(f"{self.data[participant][joint]}/*.mat")):
                name = os.path.basename(path).split(".")[0].split("_")

                if len(name) == 3:
                    intensity, move, rep = name
                    self.intensities.add(intensity)
                    trials.setdefault(move, {}).setdefault(intensity, {})[rep] = path

                elif len(name) == 2:
                    _, move = name
                    trials.setdefault(move, {})["mvc"] = path

                else:
                    raise ValueError(f"Unexpected file name: {path}")

                moves.add(move)

        return index, moves

    def load_trial(self):

        self.wrist, self.wrist_moves = self._index_joint("wrist")
        self.ankle, self.ankle_moves = self._index_joint("ankle")

        print(self.wrist)
        print(self.ankle)

        # mat = scipy.io.loadmat()

def main():
    data = Data()
    data.get_data()
    data.structure_data()
    data.load_trial()

if __name__=="__main__":
    main()
