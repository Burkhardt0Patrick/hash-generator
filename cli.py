from utils import sha256_hash, bcrypt_hash, verify_sha256, save_hash

def cli():
    print("""
====================================
        HASH GENERATOR PRO
====================================
    """)

    while True:
        print("""
------------------------------------
1 - SHA256 Generate
2 - SHA256 Verify
3 - BCRYPT Generate
4 - Exit
------------------------------------
""")

        option = input("Choose: ")

        if option == "1":
            text = input("\nEnter text: ")
            hashed = sha256_hash(text)

            print("\nSHA256 RESULT:")
            print(hashed)

            save_hash(text, hashed)
            print("Saved ✔")

        elif option == "2":
            text = input("Text: ")
            hashed = input("Hash: ")

            if verify_sha256(text, hashed):
                print("VALID ✔")
            else:
                print("INVALID ")

        elif option == "3":
            text = input("Enter text: ")
            hashed = bcrypt_hash(text)

            print("\nBCRYPT:")
            print(hashed)

        elif option == "4":
            print("Exiting...")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    cli()