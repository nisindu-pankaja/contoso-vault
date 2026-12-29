from caesar import decrypt, encrypt


def create_document(
    documents: list[dict],
    title: str,
    body: str,
    key: int,
) -> dict:
    document: dict = {
        "id": len(documents) + 1,
        "title": title,
        "body": encrypt(body, key),
        "check": encrypt("CONTOSO-VAULT", key),
    }
    documents.append(document)

    return document

#Define MINIMUM KEY & MAXIMUM KEY
MIN_KEY: int=1
MAX_KEY: int=25

MAX_TRIES: int=3 #Define Tries

#find documnet define
def find_document(documents: list[dict], number: int) -> dict | None:
    for document in documents:
        if document["id"] == number:
            return document
    return None

#check key define
def check_key(document: dict, key: int) -> bool:
    decrypted_check: str = decrypt(document["check"], key)
    return decrypted_check == "CONTOSO-VAULT"

if __name__ == "__main__":
    documents: list[dict] = []

    while True:
        print("1. Create")
        print("2. List")
        print("3. Read")
        print("4. Quit")
        choice: str = input("Choice: ")

        if choice == "1":
            title: str = input("Title: ")
            body: str = input("Body: ")
            key: int = int(input("Key: "))

            while key < MIN_KEY or key > MAX_KEY: # checking key is lower than MIN_KEY(1) and Greater than MAX_KEY(25)
                print("Key must be from 1 to 25")    
                key: int = int(input("Key: "))

            document: dict = create_document(documents, title, body, key)
            number: int = document["id"]
            print(f"Saved document {number}.")
        elif choice == "2":
            if len(documents) == 0:
                print("No documents.")
            else:
                for document in documents:
                    number = document["id"]
                    title = document["title"]
                    print(f"{number}. {title}")

        elif choice == "3":
            number: int = int(input("ID: "))
            found: dict | None = find_document(documents, number)

            if found is None:
                print("No such Document")
            else:
                tries: int = 0
                while tries < MAX_TRIES:
                    key: int = int(input("Key: "))
                    if check_key(found, key):
                        title: str = decrypt(found["title"], key)
                        body: str = decrypt(found["body"], key)
                        print(f"Body: {body}")
                        break
                    print("Wrong key.")
                    tries = tries + 1
                else:
                    print("Too many attempts.")

        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")
