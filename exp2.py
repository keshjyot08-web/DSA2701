assets = [
    ("student database","weak admistration password","credential theft"),
    ("web server","unpatched software","known software expoit"),
    ("backup drive","no physical lock","theft or loss")
]
for assest,weakness,threat in assets:
    print(f"asset:{assest}\n vulnerability: {weakness}\n threat: {threat}\n")
