login = {
  "jeymsBond" : "agent007",
  "tony_stark": "ironman101",
   "piterParker": "spider.12.12",
  "sherlok": "sher.l04"
}
username = input("login kiriting: ")
parol = input("parol kiriting: ")
for l, p  in login.items():
    if l == username:
        if p == parol:
            print("Togri parol va login")
            break
else:
    print("xatolik")
