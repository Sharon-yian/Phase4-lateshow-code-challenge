from flask_sqlalchemy import SQLAlchemy
from sqlalchemy_serializer import SerializerMixin
from sqlalchemy.orm import validates

db = SQLAlchemy()

class Episode(db.Model, SerializerMixin):
    __tablename__ = 'episodes'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String, nullable=False)
    number = db.Column(db.Integer, nullable=False)

    appearances = db.relationship(
        'Appearance',
        backref='episode',
        cascade="all, delete-orphan"
    )

    # Prevent deep recursion
    serialize_rules = ('-appearances.episode',)

    def __repr__(self):
        return f"<Episode {self.number} - {self.date}>"


class Guest(db.Model, SerializerMixin):
    __tablename__ = 'guests'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    occupation = db.Column(db.String, nullable=False)

    appearances = db.relationship(
        'Appearance',
        backref='guest',
        cascade="all, delete-orphan"
    )

    serialize_rules = ('-appearances.guest',)

    def __repr__(self):
        return f"<Guest {self.name} - {self.occupation}>"


class Appearance(db.Model, SerializerMixin):
    __tablename__ = 'appearances'

    id = db.Column(db.Integer, primary_key=True)
    rating = db.Column(db.Integer, nullable=False)
    episode_id = db.Column(db.Integer, db.ForeignKey('episodes.id'), nullable=False)
    guest_id = db.Column(db.Integer, db.ForeignKey('guests.id'), nullable=False)

    # Very important serialization rules to avoid recursion loop
    serialize_rules = ('-episode.appearances', '-guest.appearances',)

    # ── Validations ──
    @validates('rating')
    def validate_rating(self, key, value):
        if not isinstance(value, int):
            raise ValueError("Rating must be an integer")
        if value < 1 or value > 5:
            raise ValueError("Rating must be between 1 and 5 inclusive")
        return value

    def __repr__(self):
        return f"<Appearance Guest:{self.guest_id} Ep:{self.episode_id} Rating:{self.rating}>"