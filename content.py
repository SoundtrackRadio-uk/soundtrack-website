"""Soundtrack Radio – the words for the new website.

Copied from the old AIIR site (www.soundtrackradio.co.uk, 4 Dec 2026) where the words are the station's own,
and written fresh (in our own words) for the composer profiles.
"""

PRESENTERS = [
    {
        'slug': '/steve-orchard/', 'name': 'Steve Orchard', 'img': '68e6c7afb574e.jpg',
        'short': "Soundtrack Radio has been years in the planning, and I'm so excited we can share it with you.",
        'body': [
            "Soundtrack Radio has been years in the planning and I'm so excited we can finally share it with you.",
            "The music I’m going to be playing for you has some magical qualities – it can bring calm, it can be an antidote to the stresses of everyday life – and it will, from time to time, inspire you.",
            "In the mix there are some of the greatest movie themes of all time like Ennio Morricone’s “Once upon a Time in the West”, and some surprises too - listen out for Darren Korb’s theme from the video game Bastion and you'll hear how different this radio station is going to be.",
            "I’d like to hear your recommendations, so keep in touch on Facebook and Instagram where you’ll find us at Soundtrackradio UK. You could also fill in the form on our contact page.",
            "Thank you for listening, Steve.",
        ],
    },
    {
        'slug': '/matt-jamison/', 'name': 'Matt Jamison', 'img': '68e683d7ec600.jpg',
        'short': 'The musical score always has such an important role to play in the feeling of a movie.',
        'body': [
            "I can remember where I was when I first connected with film - on a family holiday on the Isle of Skye. In the corner there was a small black and white TV. My dad and I started watching a movie one evening and I remember being transfixed.",
            "The dialect. The music. The scenery. That film was The Godfather.",
            "The score has such an important role to play in the feeling of a movie. Whether it’s sweeping landscapes or building tension in a scene.",
            "I have spent the last 30 years working in radio so when the opportunity came to mix them both I jumped at the chance.",
            "If you'd like to get in touch, please use the form on our contact page.",
            "Thank you for listening, Matt.",
        ],
    },
]

# Newest first
INTERVIEWS = [
    {
        'slug': '/anthony-willis/', 'name': 'Anthony Willis', 'img': '6a74d369053e618aea6.jpg',
        'title': 'Anthony Willis interview: scoring Wuthering Heights',
        'desc': 'Composer Anthony Willis talks to Steve Orchard about scoring Wuthering Heights, his journey from choirboy to Hollywood, and working with John Powell.',
        'short': 'The composer of Wuthering Heights on his journey from choirboy to Hollywood and working with John Powell.',
        'audio': '6a74d0283781c1c5d26.mp3',
        'body': [
            "Steve Orchard has been talking to Anthony Willis, the composer of the soundtrack for the film Wuthering Heights which was released earlier this year starring Margot Robbie as Cathy and Jacob Elordi as Heathcliff.",
            "They talk about his musical journey from a Windsor College choirboy to becoming one of Hollywood's hottest composers. He studied composition at Marlborough College and the University of Bristol, then earned a graduate degree from USC. A protégé of John Powell, he contributed additional music to franchises including How to Train Your Dragon, Star Wars: Solo, Jason Bourne, Rio, and Despicable Me.",
        ],
    },
    {
        'slug': '/ilan-eshkeri/', 'name': 'Ilan Eshkeri', 'img': '69a97f962ecc6.jpg', 'img2': '69a99478a7d3c.jpg',
        'title': 'Ilan Eshkeri interview with Steve Orchard',
        'desc': 'Composer Ilan Eshkeri talks to Steve Orchard about his creative process, from the first note to the final score, and his Space Station Earth project.',
        'short': 'Ilan Eshkeri shares his creative process, from the first note to the final score, and talks about Space Station Earth.',
        'embed': 'https://timbre-player.sharp-stream.com/embed/item/206662ed-9f50-4ffd-b90b-bc0bcda7aa5f',
        'body': [
            "Ever wondered how a composer goes from 88 piano keys to music that truly means something? In this exclusive interview, Ilan Eshkeri sits down with Steve Orchard to share his creative process, from the first note to the final score.",
            'Find out more about Ilan\'s Space Station Earth project at <a href="https://spacestationearth.com" rel="noopener">spacestationearth.com</a>.',
            "<em>Our Ilan Eshkeri competition has now closed. Congratulations to our winners, Carrie in Stevenage and Patrick in Stanmore.</em>",
        ],
    },
]

# Composer profiles – written in our own words. 'search' finds an album cover on Apple Music at build time.
COMPOSERS = [
    {'slug': 'hans-zimmer', 'name': 'Hans Zimmer', 'search': 'Hans Zimmer Gladiator', 'known': 'Gladiator, Inception, Interstellar, Dune',
     'body': ["Born in Frankfurt in 1957, Hans Zimmer started out in pop and jingles in London before moving into film. He is known for mixing electronic sounds with a full orchestra, and for big, driving themes that you feel as much as hear.",
              "He has written music for well over 150 films. They include The Lion King, which won him an Oscar, as well as Gladiator, the Pirates of the Caribbean films, The Dark Knight trilogy, Inception, Interstellar, Dunkirk and Dune, which brought him a second Oscar."]},
    {'slug': 'john-williams', 'name': 'John Williams', 'search': 'John Williams Star Wars Main Title', 'known': 'Star Wars, Jaws, E.T., Indiana Jones',
     'body': ["John Williams is the composer behind some of the best-known tunes in cinema history. Born in New York in 1932, he worked as a jazz pianist and studio musician before writing for television and then film.",
              "His long partnership with Steven Spielberg gave us Jaws, Close Encounters, E.T., Jurassic Park and the Indiana Jones films, and his music for Star Wars brought the grand orchestral film score back into fashion. He also wrote the first three Harry Potter scores and has more Oscar nominations than any other living person."]},
    {'slug': 'ennio-morricone', 'name': 'Ennio Morricone', 'search': 'Ennio Morricone Once Upon a Time in the West', 'known': 'The Good, the Bad and the Ugly, The Mission',
     'body': ["Ennio Morricone (1928–2020) was an Italian composer who wrote more than 400 scores for film and television. His music for Sergio Leone’s westerns – whistles, electric guitar, choirs and that famous coyote cry – changed what a film score could sound like.",
              "Beyond the westerns, he wrote the music for The Mission, Cinema Paradiso and The Untouchables, and won an Oscar for Quentin Tarantino’s The Hateful Eight. Steve Orchard’s favourite, “Once Upon a Time in the West”, is one of his best-loved themes."]},
    {'slug': 'jeremy-soule', 'name': 'Jeremy Soule', 'search': 'Jeremy Soule Skyrim', 'known': 'The Elder Scrolls, Guild Wars',
     'body': ["Jeremy Soule is an American composer best known for his music for video games. Over his career he has scored more than 60 games.",
              "His music for The Elder Scrolls series – Morrowind, Oblivion and Skyrim – is loved by players around the world. He also wrote the music for Guild Wars, Total Annihilation and several of the Harry Potter games."]},
    {'slug': 'craig-armstrong', 'name': 'Craig Armstrong', 'search': 'Craig Armstrong Love Actually', 'known': 'Love Actually, Moulin Rouge!',
     'body': ["Craig Armstrong is a Scottish composer from Glasgow who studied at the Royal Academy of Music in London. He moves easily between orchestral writing, electronic music and pop, and has worked with Massive Attack.",
              "His film work includes Romeo + Juliet, Moulin Rouge!, Love Actually, The Great Gatsby and Far From the Madding Crowd."]},
    {'slug': 'max-richter', 'name': 'Max Richter', 'search': 'Max Richter On the Nature of Daylight', 'known': 'The Leftovers, Arrival',
     'body': ["Max Richter is a German-born British composer whose quiet, emotional music has been used in film, television, ballet and the concert hall.",
              "His piece On the Nature of Daylight has been used in films including Arrival, and he wrote the music for the TV series The Leftovers. He is also known for Sleep, an eight-hour work written to be heard overnight, and for his reworking of Vivaldi’s Four Seasons."]},
    {'slug': 'danny-elfman', 'name': 'Danny Elfman', 'search': 'Danny Elfman Edward Scissorhands', 'known': 'Batman, Edward Scissorhands, The Simpsons',
     'body': ["Danny Elfman started out as the singer and songwriter of the American band Oingo Boingo before turning to film music in the 1980s.",
              "His long partnership with director Tim Burton includes Batman, Edward Scissorhands and The Nightmare Before Christmas. He also wrote the theme tune for The Simpsons and the music for Sam Raimi’s Spider-Man films."]},
    {'slug': 'john-lunn', 'name': 'John Lunn', 'search': 'John Lunn Downton Abbey', 'known': 'Downton Abbey, The Last Kingdom',
     'body': ["John Lunn is a Scottish composer best known for the music for Downton Abbey, which won him Emmy Awards. His sweeping theme has become one of the most recognisable on British television.",
              "He went on to score the Downton Abbey films and the historical drama The Last Kingdom."]},
    {'slug': 'anthony-willis', 'name': 'Anthony Willis', 'search': 'Anthony Willis Wuthering Heights', 'known': 'Wuthering Heights', 'interview': '/anthony-willis/',
     'body': ["Anthony Willis is a British composer who went from choirboy to Hollywood. A protégé of John Powell, he worked on How to Train Your Dragon, Solo: A Star Wars Story and Despicable Me before scoring films of his own, including Wuthering Heights.",
              "Hear him talk to Steve Orchard in our composer interviews."]},
    {'slug': 'ilan-eshkeri', 'name': 'Ilan Eshkeri', 'search': 'Ilan Eshkeri Stardust', 'known': 'Stardust, Space Station Earth', 'interview': '/ilan-eshkeri/',
     'body': ["Ilan Eshkeri is a London-born composer whose film scores include Stardust, Layer Cake and The Young Victoria. His project Space Station Earth was made with footage from space.",
              "Hear him talk to Steve Orchard in our composer interviews."]},
]

ABOUT = '''
<h2>The soundtrack to your day</h2>
<p>Soundtrack Radio plays the greatest music from film, television and video games, 24 hours a day, celebrating the composers who bring stories to life on screen.</p>
<h3>Our mission</h3>
<p>To bring the world's most beautiful screen music to listeners in a way that brings calm, reflection and inspiration, and to deepen appreciation of composers and their work.</p>
<h3>Who we are</h3>
<p>Soundtrack Radio is owned by Atlantic Screen Music and run by John Dash Media. Our jingles were created by film composer Hugo de Chaire.</p>
<h3>Listen</h3>
<p>On this website, on our free app for iPhone and Android, or on Amazon Alexa.</p>
<p><a class="btn" href="/player/">Listen live</a></p>
<h2>Frequently asked questions</h2>
<details><summary>What is Soundtrack Radio?</summary><p>Soundtrack Radio is a UK radio station playing music from film, television and video games 24 hours a day. It launched on 31 October 2025 to celebrate the art of the soundtrack composer.</p></details>
<details><summary>Who is behind Soundtrack Radio?</summary><p>Soundtrack Radio is owned by Atlantic Screen Music, the film and TV score specialists, and run by John Dash Media.</p></details>
<details><summary>How can I listen?</summary><p>Listen live on this website, on the free Soundtrack Radio app for iPhone and Android, or on Amazon Alexa.</p></details>
<details><summary>What music do you play?</summary><p>Orchestral and cinematic scores from film and TV, video game soundtracks and anime music, from classic movie themes to the latest releases.</p></details>
<details><summary>Who are the presenters?</summary><p>Steve Orchard, Chairman of Atlantic Screen Group and a former Classic FM Programme Director, and Matt Jamison.</p></details>
<details><summary>How do I get in touch or suggest a soundtrack?</summary><p>Use the form on our <a href="/contact-us/">contact page</a>, or message us on Facebook or Instagram, where we are @soundtrackradiouk.</p></details>
'''
