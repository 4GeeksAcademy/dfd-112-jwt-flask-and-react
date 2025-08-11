from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()


########################
#####     User     #####
########################
class User(db.Model):
    __tablename__ = "user"
    
    id:        Mapped[int]  = mapped_column(              primary_key=True)
    email:     Mapped[str]  = mapped_column( String(120), unique=True,      nullable=False)
    password:  Mapped[str]  = mapped_column(                                nullable=False)
    is_active: Mapped[bool] = mapped_column( Boolean(),                     nullable=False)

    
    # Relationship with Favorite
    favorites: Mapped[list["Favorite"]] = relationship(
        "Favorite",
        back_populates="user",
        cascade="all, delete"
        )

    def serialize(self):
        return {
            "id":        self.id,
            "email":     self.email,
            "favorites": [fav.serialize() for fav in self.favorites]
            # do not serialize the password, its a security breach
        }


########################
#####   Favorite   #####
########################
class Favorite(db.Model):
    __tablename__ = "favorite"

    id:        Mapped[int] = mapped_column(              primary_key=True)
    item_name: Mapped[str] = mapped_column( String(255),                         nullable=False)
    user_id:   Mapped[int] = mapped_column(              ForeignKey("user.id"),  nullable=False)


    # Relationship with User
    user: Mapped["User"] = relationship(
        "User",
        back_populates="favorites"
        )

    def serialize(self):
        return {
            "id":        self.id,
            "item_name": self.item_name,
            "user_id":   self.user_id
        }