while True:
    Group=input("Welcome to the Love Live Call and response sim! Select an idol group, 'U's , 'Aquors', 'Nijisaki', 'Liella' :  ")
#set up the dictionary
    usdict={
        "Honoka": "Fight On!",
        "Kotori": "Kotori will make you into a snack, Chun-Chun!",
        "Umi": "Love Arrow, Shoot!!!",
        "Nico": "Nico Nico Nii!!!",
        "Rin": "Nya Nya Nya!!!",
        "Maki": "Maki-chan kawaii? Ka Ki Ku Ke Ko!!!",
        "Nozomi": "Nozomi power injection!",
        "Hanayo": "Somebody save me!",
        "Eli": "The clever and cute, Eli!",
    }

    aquorsdict={
        "Chika": "Kan Kan Kan",
        "Riko": "Riko chan beam!",
        "You": "Full speed Ahead!",
        "Yoshiko": "It's Yohane!",
        "Yohane" : "It is I, Yohane the fallen angel!",
        "Ruby" : "Do your Rubesty! GanbaRuby!",
        "Hanamaru" : "Ohana-Maru! Zura!",
        "Dia" : "Buu Buu! Desu wa!",
        "Mari" : "Shiny!!!",
        "Kanan" : "How about a hug? *Hugs you violently*"
    }

    nijisakidict={
        "Ayumu":"Let me hear your voice that's loud enough to reach outer space!",
        "Kasumi":"Everyone's princess, Kasumin is here!",
        "Shizuku" : "Whether it's acting or being a school idol, I'll do my best!",
        "Karin" : "Who's going to have the sexiest and most passionate performance today? Karin-senpai!",
        "Ai" : "To all my Ai-friends! I love you!",
        "Kanata" : "Let's have sweet dreams today too!",
        "Setsuna" : "Setsuna Scarlet Storm!",
        "Emma" : "Releasing negative ions!",
        "Rina" : "Rina-chan board! *blushing*",
        "Shioriko" : "I'm Nijisaki's student council president,Shioriko Mifune!",
        "Mia": "Are you ready to enjoy my stage?",
        "Lanzhu": "Hello! Today I'll introduce you to Lanzhu's friends!",
        "Yu": "If I had to choose one person, there's no way I could!",
    }

    lielladict={
        "Kanon":"I wanna eat tomatoes too! Hamburg steak would be good too-Woo!",
        "Keke":"Where's the person with the amazing voice? *She then points to you.* There's the person with the amazing voice!",
        "Chisato": "Uissu Uissu Uissu!",
        "Sumire": "Everyone, galaxy!",
        "Ren":"Autumn leaves flutter. Fleeting words turn into song. Hazuki Ren!",
        "Kinako":"Where on Earth am I?",
        "Mei": "What are you looking at!?",
        "Shiki": "I like *INSERT LIELLA MEMBER HERE*. How about you?",
        "Natsumi": "Oninatsu!",
        "Wien": "Call my name out loudly! *You call for her* Hm. I...no, we will teach you the real song!",
        "Tomari": "Everyone, today let's create the best possible synergy!",

    }

    if Group=="U's" or Group=="u's":
        groupUs=usdict.keys()
        Uscall = input("Select a member, 'Honoka', 'Kotori','Umi','Nico', 'Rin', 'Maki', 'Hanayo','Eli','Nozomi' :  ")

        if Uscall in groupUs:
            print(f'{usdict[Uscall]}')

        else:
            print(f"{Uscall} is not a member of u's")

    elif Group=="Aquors":
        groupAquors=aquorsdict.keys()
        Aquorscall = input("Select a member, 'Chika', 'Riko', 'You', 'Yoshiko', 'Hanamaru', 'Mari', 'Ruby', 'Dia', 'Kanan' :  ")

        if Aquorscall in groupAquors:
            print(f'{aquorsdict[Aquorscall]}')

        else:
            print(f"{Aquorscall} is not a member of 'Aquors'")

    elif Group=="Nijisaki":
        groupNijisaki=nijisakidict.keys()
        Nijicall = input("Select a member, 'Yu','Ayumu','Kasumi','Shizuku','Karin','Ai','Kanata','Setsuna','Emma','Rina','Shioriko','Mia','Lanzhu' :  ")

        if Nijicall in groupNijisaki:
            print(f'{nijisakidict[Nijicall]}')

        else:
            print(f"{Nijicall} is not a member of 'Nijisaki'")

    elif Group=="Liella":
        groupLiella=lielladict.keys()
        Liellacall = input("Select a member, 'Kanon','Keke', 'Chisato', 'Sumire', 'Ren', 'Kinako', 'Mei', 'Shiki', 'Natsumi', 'Wien', 'Tomari' :  ")

        if Liellacall in groupLiella:
           print(f'{lielladict[Liellacall]}')

        else:
            print(f"{Liellacall} is not a member of 'Liella'")


    else:
        print("Please select a group.")
