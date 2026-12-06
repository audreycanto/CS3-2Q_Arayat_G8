# Raiden Wayne L. Yumul
from Vince import Music

class MusicPlaylist:
    def __init__(self):
        self.musicList = []

    def add(self, music):
        self.musicList.append(music)

    def getByTitle(self, title):
        for i in range(len(self.musicList)):
            if self.musicList[i].title == title:
                return self.musicList[i]
        return None
        
    def getAll(self):
        return self.musicList

    def removeByTitle(self, title):
        for i in range(len(self.musicList)):
            if self.musicList[i].title == title:
                songHolder = self.musicList[i]
                self.musicList.remove(self.musicList[i])
                return songHolder
        return None

    def count(self):
        return len(self.musicList)
