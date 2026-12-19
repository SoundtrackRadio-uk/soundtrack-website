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
    {
        'slug': '/john-dash/', 'name': 'John Dash', 'img': 'john-dash.jpg',
        'short': "From Ennio Morricone to Koji Kondo – every track we play started life as part of a story.",
        'body': [
            "I've spent more than 30 years in radio, and I've never worked on a station quite like this one.",
            "Every track we play started life as part of a story – a film, a TV drama or a video game – and yet so much of it stands on its own. You might hear Ennio Morricone's \u201cOnce Upon a Time in the West\u201d, then Joe Hisaishi's music for Spirited Away, then something from Hildur Guðnadóttir or the latest game soundtrack. Somehow it all belongs together.",
            "That's what I love about Soundtrack Radio. It can take you somewhere else for a few minutes, help you switch off at the end of a long day, or remind you of a film you haven't thought about in years.",
            "If there's a soundtrack you'd love to hear, tell us – use the form on our contact page or WhatsApp us.",
            "Thank you for listening, John.",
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
<h2>The greatest screen music ever written</h2>
<p>Soundtrack Radio plays the greatest music from film, television and video games, 24 hours a day, celebrating the composers who bring stories to life on screen.</p>
<h3>Our mission</h3>
<p>To bring the world's most beautiful screen music to listeners in a way that brings calm, reflection and inspiration, and to deepen appreciation of composers and their work.</p>
<h3>Who we are</h3>
<p>Soundtrack Radio is owned by Atlantic Screen Music. Our jingles were created by film composer Hugo de Chaire.</p>
<h3>Listen</h3>
<p>On this website, on our free app for iPhone and Android, or on smart speakers.</p>
<p><a class="btn" href="/player/">Listen live</a></p>
<h2>Frequently asked questions</h2>
<details><summary>What is Soundtrack Radio?</summary><p>Soundtrack Radio is a UK radio station playing music from film, television and video games 24 hours a day. It launched on 31 October 2025 to celebrate the art of the soundtrack composer.</p></details>
<details><summary>Who is behind Soundtrack Radio?</summary><p>Soundtrack Radio is owned by Atlantic Screen Music, the film and TV score specialists.</p></details>
<details><summary>How can I listen?</summary><p>Listen live on this website, on the free Soundtrack Radio app for iPhone and Android, or on smart speakers.</p></details>
<details><summary>What music do you play?</summary><p>Orchestral and cinematic scores from film and TV, video game soundtracks and anime music, from classic movie themes to the latest releases.</p></details>
<details><summary>Who are the presenters?</summary>
<p><a href="/steve-orchard/">Steve Orchard</a> is Chairman of Atlantic Screen Group and a former Programme Director of Classic FM. Soundtrack Radio was years in the planning for him, and he hosts our composer interviews.</p>
<p><a href="/matt-jamison/">Matt Jamison</a> has spent more than 30 years working in radio. He fell in love with film music watching The Godfather on a little black and white TV on a family holiday on the Isle of Skye, and jumped at the chance to bring his two passions together.</p>
<p><a href="/john-dash/">John Dash</a> has more than 30 years in radio, including running Piccadilly Radio in Manchester and Radio Clyde in Glasgow. He is a Fellow of the Radio Academy.</p></details>
<details><summary>How do I get in touch?</summary><p>Use the form on our <a href="/contact-us/">contact page</a>, WhatsApp us, or message us on Facebook or Instagram, where we are @soundtrackradiouk.</p></details>
'''

# More composers (added Sat 5 Dec 2026) – written in our own words.
def _c(slug, name, search, known, *body, wiki=None):
    return {'slug': slug, 'name': name, 'search': search, 'known': known, 'body': list(body), 'wiki': wiki or name.replace(' ', '_')}

COMPOSERS += [
    _c('james-horner', 'James Horner', 'James Horner Titanic', 'Titanic, Braveheart, Apollo 13',
       "James Horner (1953–2015) was an American composer with a gift for big, heartfelt melodies. He often used Celtic pipes and choirs to give his music its sweeping feel.",
       "His scores include Braveheart, Apollo 13, Avatar and Titanic, which won him two Oscars – one for the score and one for the song My Heart Will Go On."),
    _c('howard-shore', 'Howard Shore', 'Howard Shore Fellowship of the Ring', 'The Lord of the Rings, The Hobbit',
       "Howard Shore is a Canadian composer who spent years as the musical director of Saturday Night Live before working closely with director David Cronenberg.",
       "He is best known for his music for Peter Jackson’s The Lord of the Rings trilogy, which won him three Oscars, and for The Hobbit films. He also wrote the music for The Silence of the Lambs."),
    _c('thomas-newman', 'Thomas Newman', 'Thomas Newman American Beauty', 'The Shawshank Redemption, Finding Nemo, Skyfall',
       "Thomas Newman comes from one of Hollywood’s great musical families – his father Alfred Newman wrote the famous 20th Century Fox fanfare.",
       "His delicate, shimmering style can be heard in The Shawshank Redemption, American Beauty, Finding Nemo, WALL-E, 1917 and the James Bond films Skyfall and Spectre."),
    _c('alan-silvestri', 'Alan Silvestri', 'Alan Silvestri Back to the Future', 'Back to the Future, Forrest Gump, Avengers',
       "Alan Silvestri is an American composer whose long partnership with director Robert Zemeckis began with Romancing the Stone.",
       "Their films together include the Back to the Future trilogy, Who Framed Roger Rabbit and Forrest Gump. He also wrote the music for Predator and the Avengers films."),
    _c('james-newton-howard', 'James Newton Howard', 'James Newton Howard Hunger Games', 'The Hunger Games, The Sixth Sense, Fantastic Beasts',
       "James Newton Howard started out as a keyboard player with Elton John’s band before turning to film music.",
       "His many scores include Pretty Woman, The Sixth Sense, King Kong, The Hunger Games films and the Fantastic Beasts series, and he worked with Hans Zimmer on Batman Begins and The Dark Knight."),
    _c('michael-giacchino', 'Michael Giacchino', 'Michael Giacchino Up', 'Up, The Incredibles, Lost',
       "Michael Giacchino began his career writing music for video games, including the Medal of Honor series, before moving into TV and film.",
       "He wrote the music for the TV series Lost and for Pixar’s The Incredibles, Ratatouille and Up, which won him an Oscar. He has also scored Star Trek, Rogue One and The Batman."),
    _c('alexandre-desplat', 'Alexandre Desplat', 'Alexandre Desplat Grand Budapest Hotel', 'The Grand Budapest Hotel, The Shape of Water',
       "Alexandre Desplat is a French composer known for elegant, finely detailed music. He worked in French cinema for many years before his international breakthrough.",
       "He won Oscars for The Grand Budapest Hotel and The Shape of Water, and his other scores include The King’s Speech, The Queen and the last two Harry Potter films."),
    _c('ludwig-goransson', 'Ludwig Göransson', 'Ludwig Goransson Oppenheimer', 'Oppenheimer, Black Panther, The Mandalorian',
       "Ludwig Göransson is a Swedish composer and producer who works in film, television and pop music.",
       "He won Oscars for Black Panther and Oppenheimer, wrote the music for Tenet and the Creed films, and created the theme for The Mandalorian."),
    _c('hildur-gudnadottir', 'Hildur Guðnadóttir', 'Hildur Gudnadottir Joker', 'Joker, Chernobyl',
       "Hildur Guðnadóttir is an Icelandic cellist and composer whose dark, haunting music is built around her own cello playing.",
       "She won an Oscar for Joker and an Emmy for the TV drama Chernobyl, and also wrote the music for Women Talking and Tár."),
    _c('rachel-portman', 'Rachel Portman', 'Rachel Portman Chocolat', 'Emma, Chocolat, The Cider House Rules',
       "Rachel Portman is an English composer who made history in 1997 as the first woman to win the Oscar for best original score, for Emma.",
       "Her warm, lyrical scores also include The Cider House Rules, Chocolat and Never Let Me Go."),
    _c('jerry-goldsmith', 'Jerry Goldsmith', 'Jerry Goldsmith Alien', 'Alien, Star Trek, Planet of the Apes',
       "Jerry Goldsmith (1929–2004) was one of the most inventive American film composers, happy to try unusual instruments and sounds.",
       "His scores include Planet of the Apes, Chinatown, Alien, Poltergeist and several Star Trek films, and he won an Oscar for The Omen."),
    _c('john-barry', 'John Barry', 'John Barry Out of Africa', 'James Bond, Out of Africa, Dances with Wolves',
       "John Barry (1933–2011) was born in York and became one of Britain’s greatest film composers. He shaped the sound of James Bond, working on eleven of the films.",
       "He won five Oscars, including for Born Free, Out of Africa and Dances with Wolves."),
    _c('bernard-herrmann', 'Bernard Herrmann', 'Bernard Herrmann Vertigo', 'Psycho, Vertigo, Citizen Kane',
       "Bernard Herrmann (1911–1975) was an American composer who wrote the music for Orson Welles’s Citizen Kane.",
       "He is best remembered for his work with Alfred Hitchcock – Vertigo, North by Northwest and the famous shrieking strings of Psycho. His last score was Taxi Driver."),
    _c('vangelis', 'Vangelis', 'Vangelis Chariots of Fire', 'Chariots of Fire, Blade Runner',
       "Vangelis (1943–2022) was a Greek composer who taught himself music and became a pioneer of the synthesiser.",
       "His theme for Chariots of Fire won an Oscar and topped the charts, and his music for Blade Runner is one of the most influential electronic film scores ever written."),
    _c('ramin-djawadi', 'Ramin Djawadi', 'Ramin Djawadi Game of Thrones', 'Game of Thrones, Westworld, Iron Man',
       "Ramin Djawadi is a German-Iranian composer who began his career working with Hans Zimmer.",
       "He wrote the music for the first Iron Man film, but is best known for television – Game of Thrones, House of the Dragon and Westworld."),
    _c('harry-gregson-williams', 'Harry Gregson-Williams', 'Harry Gregson-Williams Narnia', 'Shrek, The Chronicles of Narnia, Metal Gear Solid',
       "Harry Gregson-Williams is an English composer who was a choirboy at St John’s College, Cambridge, before moving into film music.",
       "He has written the music for the Shrek films, The Chronicles of Narnia, Kingdom of Heaven and The Martian, as well as the Metal Gear Solid video games."),
    _c('patrick-doyle', 'Patrick Doyle', 'Patrick Doyle Sense and Sensibility', 'Henry V, Sense and Sensibility, Brave',
       "Patrick Doyle is a Scottish composer and actor from South Lanarkshire who made his name working with Kenneth Branagh, starting with Henry V.",
       "His scores include Sense and Sensibility, Harry Potter and the Goblet of Fire, Thor and Disney Pixar’s Brave."),
    _c('david-arnold', 'David Arnold', 'David Arnold Casino Royale', 'James Bond, Independence Day, Sherlock',
       "David Arnold is an English composer from Luton who wrote the music for five James Bond films, from Tomorrow Never Dies to Quantum of Solace.",
       "He also scored Stargate and Independence Day, and wrote the music for the BBC’s Sherlock with Michael Price."),
    _c('dario-marianelli', 'Dario Marianelli', 'Dario Marianelli Atonement', 'Atonement, Pride & Prejudice',
       "Dario Marianelli is an Italian composer who trained in Florence and London and has made his career in British film.",
       "He won an Oscar for Atonement – whose score includes the clatter of a typewriter – and also wrote the music for Pride & Prejudice, Anna Karenina and Darkest Hour."),
    _c('joe-hisaishi', 'Joe Hisaishi', 'Joe Hisaishi Spirited Away', 'Spirited Away, My Neighbour Totoro',
       "Joe Hisaishi is a Japanese composer best known for his long partnership with Hayao Miyazaki and Studio Ghibli.",
       "His music for Nausicaä, My Neighbour Totoro, Princess Mononoke, Spirited Away and Howl’s Moving Castle is loved around the world."),
    _c('nobuo-uematsu', 'Nobuo Uematsu', 'Nobuo Uematsu Final Fantasy', 'Final Fantasy',
       "Nobuo Uematsu is a Japanese composer who taught himself music and went on to become one of the most famous names in video game music.",
       "He wrote the music for most of the Final Fantasy games, and pieces such as Aerith’s Theme and One-Winged Angel are now played by orchestras around the world."),
    _c('koji-kondo', 'Koji Kondo', 'Koji Kondo Super Mario', 'Super Mario Bros., The Legend of Zelda',
       "Koji Kondo is a Japanese composer who joined Nintendo in the early 1980s.",
       "He wrote the music for Super Mario Bros. and The Legend of Zelda – tunes that millions of people can hum, and some of the best-known music in video games."),
    _c('austin-wintory', 'Austin Wintory', 'Austin Wintory Journey', 'Journey, The Banner Saga',
       "Austin Wintory is an American composer best known for his music for video games.",
       "His score for Journey became the first video game soundtrack nominated for a Grammy Award, and he has also written the music for The Banner Saga and Assassin’s Creed Syndicate."),
    _c('bear-mccreary', 'Bear McCreary', 'Bear McCreary God of War', 'God of War, Battlestar Galactica, The Walking Dead',
       "Bear McCreary is an American composer who works across television, film and games.",
       "He made his name with Battlestar Galactica and wrote the theme for The Walking Dead. He has also scored the God of War games, Outlander and The Lord of the Rings: The Rings of Power."),
    _c('debbie-wiseman', 'Debbie Wiseman', 'Debbie Wiseman Wolf Hall', 'Wilde, Wolf Hall',
       "Debbie Wiseman is an English composer and conductor from London, and a familiar name to Classic FM listeners.",
       "Her scores include the film Wilde and the BBC drama Wolf Hall, and she was made an OBE for services to music."),
    _c('clint-mansell', 'Clint Mansell', 'Clint Mansell Requiem for a Dream', 'Requiem for a Dream, Black Swan, Moon',
       "Clint Mansell is an English composer from Coventry who was the frontman of the band Pop Will Eat Itself before turning to film.",
       "His piece Lux Aeterna from Requiem for a Dream has been used in countless trailers. He has also scored Black Swan, Moon and Stoker."),
    _c('john-powell', 'John Powell', 'John Powell How to Train Your Dragon', 'How to Train Your Dragon, The Bourne Identity',
       "John Powell is an English composer from London whose energetic, colourful music suits both action and animation.",
       "He wrote the music for How to Train Your Dragon, the Bourne films, Happy Feet and Solo: A Star Wars Story. Anthony Willis, who we interviewed, worked with him for many years."),
    _c('daniel-pemberton', 'Daniel Pemberton', 'Daniel Pemberton Spider-Verse', 'Spider-Man: Into the Spider-Verse, Steve Jobs',
       "Daniel Pemberton is an English composer who started making music on computers as a teenager.",
       "His playful, inventive scores include Steve Jobs, The Man from U.N.C.L.E., Enola Holmes and the Spider-Man: Spider-Verse films."),
    _c('lorne-balfe', 'Lorne Balfe', 'Lorne Balfe Mission Impossible Fallout', 'Mission: Impossible, The Lego Batman Movie',
       "Lorne Balfe is a Scottish composer from Inverness who began his career in Hans Zimmer’s team.",
       "He has written the music for recent Mission: Impossible films, The Lego Batman Movie and the TV series His Dark Materials, and worked on Top Gun: Maverick."),
    _c('gustavo-santaolalla', 'Gustavo Santaolalla', 'Gustavo Santaolalla Brokeback Mountain', 'Brokeback Mountain, Babel, The Last of Us',
       "Gustavo Santaolalla is an Argentine musician and composer known for spare, guitar-led music.",
       "He won Oscars two years running, for Brokeback Mountain and Babel, and wrote the music for The Last of Us video games and TV series."),
    _c('olafur-arnalds', 'Ólafur Arnalds', 'Olafur Arnalds Broadchurch', 'Broadchurch',
       "Ólafur Arnalds is an Icelandic composer who mixes piano and strings with gentle electronics.",
       "He won a BAFTA for his music for the ITV drama Broadchurch."),
    _c('michael-nyman', 'Michael Nyman', 'Michael Nyman The Piano', 'The Piano, The Draughtsman’s Contract',
       "Michael Nyman is an English composer from London known for driving, repeating patterns of notes.",
       "His long partnership with director Peter Greenaway began with The Draughtsman’s Contract, and his music for Jane Campion’s The Piano became a best-selling album."),
    _c('nino-rota', 'Nino Rota', 'Nino Rota The Godfather', 'The Godfather, La Dolce Vita',
       "Nino Rota (1911–1979) was an Italian composer who wrote the music for almost all of Federico Fellini’s films, including La Strada and La Dolce Vita.",
       "He is also remembered for The Godfather, and won an Oscar for The Godfather Part II."),
    _c('maurice-jarre', 'Maurice Jarre', 'Maurice Jarre Lawrence of Arabia', 'Lawrence of Arabia, Doctor Zhivago',
       "Maurice Jarre (1924–2009) was a French composer whose work with director David Lean brought him worldwide fame.",
       "He won Oscars for Lawrence of Arabia, Doctor Zhivago – with its famous Lara’s Theme – and A Passage to India."),
    _c('elmer-bernstein', 'Elmer Bernstein', 'Elmer Bernstein Magnificent Seven', 'The Magnificent Seven, The Great Escape',
       "Elmer Bernstein (1922–2004) was an American composer who wrote music for more than 150 films.",
       "His rousing themes for The Magnificent Seven and The Great Escape are among the best known in cinema, and he won an Oscar for Thoroughly Modern Millie."),
    _c('yoko-shimomura', 'Yoko Shimomura', 'Yoko Shimomura Kingdom Hearts', 'Kingdom Hearts, Street Fighter II',
       "Yoko Shimomura is a Japanese composer and one of the best-known women in video game music.",
       "She wrote the music for Street Fighter II and the Kingdom Hearts series, as well as Final Fantasy XV."),
]

# Longer profiles (5 Dec 2026) replace the short ones where written
from bios import BIOS as _BIOS
for _c2 in COMPOSERS:
    if _c2['slug'] in _BIOS:
        _c2['body'] = _BIOS[_c2['slug']]
