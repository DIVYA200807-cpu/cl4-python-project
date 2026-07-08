class ArtGallery:
    def __init__(self, gallery_name, location):
        self.gallery_name = gallery_name
        self.location = location
        self.artworks = []
        print("Welcome to", self.gallery_name)
        print("Location:", self.location)

    def add_artwork(self):
        artwork = input("Enter artwork name: ")
        self.artworks.append(artwork)
        print("Artwork added successfully!")

    def remove_artwork(self):
        artwork = input("Enter artwork name to remove: ")
        if artwork in self.artworks:
            self.artworks.remove(artwork)
            print("Artwork removed successfully!")
        else:
            print("Artwork not found!")

    def update_artwork(self):
        old = input("Enter artwork name to update: ")
        if old in self.artworks:
            new = input("Enter new artwork name: ")
            index = self.artworks.index(old)
            self.artworks[index] = new
            print("Artwork updated successfully!")
        else:
            print("Artwork not found!")

    def display_artworks(self):
        if len(self.artworks) == 0:
            print("No artworks available.")
        else:
            print("\nArt Gallery Collection:")
            for art in self.artworks:
                print("-", art)

    def __del__(self):
        print("Art Gallery Closed. Thank you!")

gallery = ArtGallery("Creative Art Gallery", "Delhi")

while True:
    print("\n===== MENU =====")
    print("1. Add Artwork")
    print("2. Remove Artwork")
    print("3. Update Artwork")
    print("4. Display Artworks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        gallery.add_artwork()
    elif choice == "2":
        gallery.remove_artwork()
    elif choice == "3":
        gallery.update_artwork()
    elif choice == "4":
        gallery.display_artworks()
    elif choice == "5":
        print("Exiting Program...")
        del gallery
        break
    else:
        print("Invalid Choice! Please try again.")