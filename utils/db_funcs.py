import os
from time import perf_counter

from dotenv import load_dotenv
from sqlalchemy import VARCHAR, Boolean, Column, Integer, Text, create_engine, select
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

Base = declarative_base()
engine = create_engine(
    f"postgresql+psycopg2://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
)
Session = sessionmaker(bind=engine)


class ChatBot(Base):
    __tablename__ = "chat_bot"
    __table_args__ = {"schema": "hpip"}

    chat_bot_id = Column(Integer, primary_key=True)
    history_id = Column(VARCHAR)
    user_id = Column(Integer)
    chat_title = Column(Text)
    status = Column(Boolean)
    created_by = Column(VARCHAR)
    updated_by = Column(VARCHAR)


with Session() as session:
    start = perf_counter()
    try:
        data = session.execute(select(ChatBot.chat_bot_id, ChatBot.status))
        data = data.all()
        print(data)
        # data = data.scalars().all()
        # for i in data:
        #     print("\n\n")
        #     print(i.__dict__)
        #     print("\n\n", "__ " * 45)
        # print(len(data))
        end = perf_counter()
        print(f"Total time is {end-start:.6f}")
    except Exception:
        raise
