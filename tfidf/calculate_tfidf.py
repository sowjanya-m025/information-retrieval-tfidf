import re
import math
from operator import itemgetter


def get_content(docs):
    contents = []
    for doc in docs:
        text = doc[2].lower()
        text = re.sub('[^a-zA-Z]+', ' ', text)
        contents.append(text)
    return contents


def tokenizing(docs):
    stopwords = {
        'and','the','is','in','at','of','a','to','for','on','with','as',
        'by','an','be','this','that','from','it','are','was','were','will','can'
    }

    return [
        [w for w in doc.split() if w not in stopwords]
        for doc in docs
    ]


def tfidf(tokens):
    N = len(tokens)

    words = sorted(set(w for doc in tokens for w in doc))

    tf = []
    for doc in tokens:
        freq = {w: 0 for w in words}
        for w in doc:
            freq[w] += 1
        tf.append(freq)

    df = {w: 0 for w in words}
    for doc in tf:
        for w in doc:
            if doc[w] > 0:
                df[w] += 1

    idf = {
        w: 1 + math.log10((N + 1) / (df[w] + 1))
        for w in words
    }

    tfidf_table = []
    for doc in tf:
        tfidf_table.append({w: doc[w] * idf[w] for w in words})

    return tfidf_table


def search_keyword(query_tokens, docs, tfidf_table):

    scores = []
    for doc in tfidf_table:
        scores.append(sum(doc.get(q, 0) for q in query_tokens))

    ranked = []
    for i in range(len(docs)):
        d = docs[i].copy()
        d.append(round(scores[i], 4))
        ranked.append(d)

    return sorted(ranked, key=itemgetter(4), reverse=True)


def get_result(keyword):

    # 🔥 FULL RESTORED DATASET (NO REMOVALS)
    docs = [
        [1, "DBMS",
         "Database management system SQL tables joins normalization transactions keys",
         "https://www.youtube.com/watch?v=HXV3zeQKqGY"],

        [2, "Cyber Security",
         "security encryption hacking firewall malware cyber protection system attack",
         "https://www.youtube.com/watch?v=inWWhr5tnEA"],

        [3, "Operating Systems",
         "process scheduling memory management cpu deadlock threads synchronization",
         "https://www.youtube.com/watch?v=26QPDBe-NB8"],

        [4, "Computer Networks",
         "tcp ip osi model routing switching protocols communication internet network",
         "https://www.youtube.com/watch?v=3QhU9jd03a0"],

        [5, "Machine Learning",
         "classification regression training data models prediction ai supervised learning",
         "https://www.youtube.com/watch?v=aircAruvnKk"],

        [6, "Data Structures",
         "stack queue tree graph linked list hashing algorithms sorting searching",
         "https://www.youtube.com/watch?v=RBSGKlAvoiM"],

        [7, "Artificial Intelligence",
         "ai neural networks deep learning intelligent systems reasoning expert systems",
         "https://www.youtube.com/watch?v=2ePf9rue1Ao"],

        [8, "Web Development",
         "html css javascript frontend backend web applications development frameworks",
         "https://www.youtube.com/watch?v=Q33KBiDriJY"],

        [9, "Cloud Computing",
         "aws azure storage virtualization scalable distributed systems cloud services",
         "https://www.youtube.com/watch?v=2LaAJq1lB1Q"],

        [10, "Software Engineering",
         "sdlc testing agile design development lifecycle engineering requirements analysis",
         "https://www.youtube.com/watch?v=O753uuutqH8"]
    ]

    contents = get_content(docs)
    tokens = tokenizing(contents)
    tfidf_table = tfidf(tokens)

    query_tokens = keyword.lower().split() if keyword else []

    return search_keyword(query_tokens, docs, tfidf_table)