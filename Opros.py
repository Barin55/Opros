from sqlalchemy import create_engine as ce
from sqlalchemy.orm import declarative_base as db
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import sessionmaker as sm


engine = ce("sqlite:///Opros.db")
base = db()
class Table(base):
    __tablename__ = "results"
    id = Column(Integer, primary_key = True)
    answer1 = Column(String)
    answer2 = Column(String)
    answer3 = Column(String)
    answer4 = Column(String)
    answer5 = Column(String)
    answer6 = Column(String)
    answer7 = Column(String)
base.metadata.create_all(engine)
session = sm(engine)
s = session()
spisokvoprosov = ["Как дела?", "Сколько тебе лет?", "Который час?", "ФИО?", "Да или Нет", "Мальчик вырос в камышах?", "Ультима тест?"]
spisokotvetov = [None, None, None, None, None, None, None]
data = s.query(Table).all()
if data:
    ld = data[-1]
    id = ld.id
    spisokotvetov = [ld.answer1, ld.answer2, ld.answer3, ld.answer4, ld.answer5, ld.answer6, ld.answer7]
    if None in spisokotvetov:
        startindex = spisokotvetov.index(None)
        for i, elem in enumerate(spisokvoprosov[startindex:]):
            spisokotvetov[i + startindex] = input(elem + " ")
            otvet = Table(id = id, answer1 = spisokotvetov[0], answer2 = spisokotvetov[1], answer3 = spisokotvetov[2], answer4 = spisokotvetov[3], answer5 = spisokotvetov[4], answer6 = spisokotvetov[5], answer7 = spisokotvetov[6])
            s.merge(otvet)
            s.commit()
else:
    id = 0
spisokotvetov = [None, None, None, None, None, None, None]
id += 1
for ind, elem in enumerate(spisokvoprosov):
    spisokotvetov[ind] = input(elem + " ")
    otvet = Table(id = id, answer1 = spisokotvetov[0], answer2 = spisokotvetov[1], answer3 = spisokotvetov[2], answer4 = spisokotvetov[3], answer5 = spisokotvetov[4], answer6 = spisokotvetov[5], answer7 = spisokotvetov[6])
    s.merge(otvet)
    s.commit()