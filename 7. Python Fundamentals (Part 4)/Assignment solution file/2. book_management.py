'''
| Concept: Classes & Objects
Q2. Create a class Book with the following attributes:
•	title
•	author
•	list of reviews 
And add methods to:
•	add a new review
•	count reviews
•	display all reviews
'''
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.reviews = []    # list of reviews

    # Method to add a new review
    def add_review(self, review):
        self.reviews.append(review)
        print("Review added!")
    
    # Method to count reviews
    def count_review(self):
        return len(self.reviews)
    
    # Method to display all review
    def display_all_reviews(self):
        if not self.reviews:
            print("No reviews available.")
        else:
            print(f"Reviews for {self.title}: ")
            for rev in self.reviews:
                print(rev)

b1 = Book("C Language", "Milan")

b1.add_review(4)
b1.add_review(3)
b1.add_review(5)

print("Total reviews: ", b1.count_review())

b1.display_all_reviews()