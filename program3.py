books = {
    101: "Python Programming",
    102: "Data Structures",
    103: "Operating Systems",
    104: "Database Management System",
    105: "Computer Networks",
    106: "Artificial Intelligence",
    107: "Machine Learning",
    108: "Web Development"
}
book_number = int(input("Enter the book number: "))

if book_number in books:
    print("Book Name:", books[book_number])
else:
    print("Book not found!")