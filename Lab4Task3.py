class Node:
    def __init__(self, song):
        self.song = song
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None

    def add_song(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head

            while temp.next != self.head:
                temp = temp.next

            temp.next = new_node
            new_node.next = self.head

    def display(self):
        if self.head is None:
            print("Playlist is Empty")
            return

        temp = self.head

        while True:
            print(temp.song)
            temp = temp.next

            if temp == self.head:
                break


p = Playlist()

p.add_song("Song A")
p.add_song("Song B")
p.add_song("Song C")

print("Music Playlist:")
p.display()