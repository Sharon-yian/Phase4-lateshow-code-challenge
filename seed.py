from app import app, db
from models import Episode, Guest, Appearance

def seed_data():
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        # Create episodes
        ep1 = Episode(date="1/11/99", number=1)
        ep2 = Episode(date="1/12/99", number=2)
        
        # Create guests
        guest1 = Guest(name="Michael J. Fox", occupation="actor")
        guest2 = Guest(name="Sandra Bernhard", occupation="comedian")
        
        # Add to session
        db.session.add_all([ep1, ep2, guest1, guest2])
        db.session.commit()
        
        # Create appearances
        app1 = Appearance(rating=4, episode_id=ep1.id, guest_id=guest1.id)
        app2 = Appearance(rating=3, episode_id=ep2.id, guest_id=guest2.id)
        
        db.session.add_all([app1, app2])
        db.session.commit()
        
        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_data()