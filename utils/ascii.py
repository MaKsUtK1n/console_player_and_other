from PIL import Image
from cv2 import VideoCapture
from os import get_terminal_size, remove, system
from cv2 import imwrite
from sys import stdout
from time import sleep


ASCII_SYMBOLS = {
                7: ".",
                6: "~",
                5: "-",
                4: "+",
                3: "0",
                2: "7",
                1: "8",
                0: "#"}

ASCII_SYMBOLS_REVERSED = {
                0: ".",
                1: "~",
                2: "-",
                3: "+",
                4: "0",
                5: "7",
                6: "8",
                7: "#"}


CLEAR = "\x1b[H\x1b[3J"




class asciiArt:
    def __init__(self, pathToImage, xSize: int = int(get_terminal_size().columns)) -> None:
        self.image = Image.open(pathToImage)
        x, y = self.image.size
        rx, ry = xSize, int((xSize / (x/y)) / 2)
        self.image = self.image.resize((rx, ry), Image.Resampling.LANCZOS)
        self._created = False
    
    def createAscii(self):
        image = self.image.convert("L")
        ascii = ''
        pixels = []
        for y in range(1, image.size[1]):
            for x in range(1, image.size[0]):
                pixels.append(image.getpixel((x, y)))
        if len(list(filter(lambda pixel: pixel <= 63, pixels))) >= len(list(filter(lambda pixel: pixel >= 191 , pixels))):
            darker = False
        else: 
            darker = True
        for y in range(1, image.size[1]):
            for x in range(1, image.size[0]):
                pixel = image.getpixel((x, y))
                if darker:
                    ascii += ASCII_SYMBOLS[pixel // 32]
                else:
                    ascii += ASCII_SYMBOLS_REVERSED[pixel // 32]
            ascii += "\n"
        return ascii


    def createColored(self, symbol: str = "▉"):
        image = self.image.convert("RGB")
        ascii = ''
        for y in range(1, image.size[1]):
            for x in range(1, image.size[0]):        
                r, g, b = image.getpixel((x, y))
                coloredString = f"\033[38;2;{r};{g};{b}m\033[48;2;{r};{g};{b}m{symbol}"
                ascii += coloredString
            ascii += "\n"
        return ascii + "\033[0m"






class VideoPlay:
    def __init__(self, pathToVideo, xSize: int = int(get_terminal_size().columns), mode: str = "ascii") -> None:
        self.video = VideoCapture(pathToVideo)
        self.xSize = xSize
        if mode not in ("colors", "ascii"): raise TypeError("Mode must be colors or ascii")
        self.mode = mode
        self._shots = []
        self.shots = []
    
    def getShots(self):
        success,image = self.video.read()
        if self.mode != "ascii":
            self.shotsCooldown = 1 / 20
            count = 0
            while success:
                if count % 3 == 0:
                    imwrite(f"frame.jpg", image) 
                    img = asciiArt("frame.jpg", self.xSize)
                    self._shots.append( img )
                    remove("frame.jpg")
                count += 1
                success,image = self.video.read()
        else:
            self.shotsCooldown = 1 / 30
            while success:
                imwrite(f"frame.jpg", image) 
                img = asciiArt("frame.jpg", self.xSize)
                self._shots.append( img )
                remove("frame.jpg")
                success,image = self.video.read()


    def shotsWork(self):
        for shot in self._shots:
            match self.mode:
                case "ascii":
                    self.shots.append(shot.createAscii())
                case "colors":
                    self.shots.append(shot.createColored())



if __name__ == "__main__":
    # asc = asciiArt("test.jpg", 110)
    # print(asc.createColored())
    avid = VideoPlay("test.mp4", 120, mode="ascii")
    avid.getShots()
    avid.shotsWork()
    for text in avid.shots:
        stdout.write(CLEAR + text)
        sleep(avid.shotsCooldown)