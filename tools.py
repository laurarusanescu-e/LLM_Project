book_summaries_dict = {
    "The Hobbit": (
        "Bilbo Baggins, un hobbit confortabil și fără aventuri, este atras "
        "într-o misiune de a recupera comoara piticilor păzită de dragonul Smaug. "
        "Pe parcursul călătoriei descoperă curajul interior și prieteni neașteptați. "
        "O poveste plină de magie, creaturi fantastice și momente tensionate."
    ),
    "1984": (
        "Romanul lui George Orwell descrie o societate distopică aflată sub control total. "
        "Oamenii sunt supravegheați constant de Big Brother, iar gândirea liberă este crimă. "
        "Winston Smith încearcă să reziste acestui regim opresiv. "
        "O poveste despre libertate, adevăr și manipulare ideologică."
    ),
    "Harry Potter and the Philosopher's Stone": (
        "Harry, un orfan, descoperă că este vrăjitor și merge la Hogwarts. "
        "Împreună cu prietenii săi, Ron și Hermione, înfruntă primele pericole magice. "
        "Cartea explorează prietenia, curajul și lupta împotriva răului."
    ),
    "The Lord of the Rings: The Fellowship of the Ring": (
        "Frodo primește Inelul Puterii și trebuie să-l ducă la Muntele Osândei. "
        "Alături de prieteni și aliați formează Frăția Inelului. "
        "Teme principale: sacrificiu, prietenie și lupta dintre bine și rău."
    ),
    "To Kill a Mockingbird": (
        "Povestea lui Scout Finch în sudul Americii, în timpul marii depresii. "
        "Tatăl ei, avocatul Atticus, apără un bărbat de culoare acuzat pe nedrept. "
        "Cartea explorează justiția, prejudecățile și compasiunea."
    ),
    "Pride and Prejudice": (
        "Elizabeth Bennet și familia ei navighează prin relații, statut social și prejudecăți. "
        "Relația tensionată dintre Elizabeth și domnul Darcy se transformă în iubire. "
        "O satiră a societății englezești și a normelor sociale."
    ),
    "The Catcher in the Rye": (
        "Holden Caulfield, un adolescent rebel, povestește câteva zile din viața lui la New York. "
        "Explorează teme precum alienarea, nevoia de autenticitate și trecerea spre maturitate."
    ),
    "Brave New World": (
        "Aldous Huxley descrie o societate viitoare unde oamenii sunt controlați prin tehnologie și plăcere. "
        "Independența și emoțiile reale sunt reprimate. "
        "Cartea ridică întrebări despre libertate, fericire și manipulare socială."
    ),
    "The Great Gatsby": (
        "Jay Gatsby, un milionar misterios, își organizează petreceri fastuoase pentru a recâștiga iubirea lui Daisy. "
        "Povestea este narată de Nick Carraway și explorează visul american, iubirea și iluzia succesului."
    ),
    "Moby Dick": (
        "Căpitanul Ahab pornește într-o expediție obsesivă pentru a vâna balena albă, Moby Dick. "
        "Povestea explorează destinul, natura distructivă a obsesiei și lupta omului cu forțele naturii."
    )
}

def get_summary_by_title(title: str) -> str:
    return book_summaries_dict.get(title, "Sorry, I don’t have this book.")
