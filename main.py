from database import create_tables
from triggers import create_triggers
from interface import lancer_interface

# Création base et tables
create_tables()

# Création triggers
create_triggers()

# Lancer application
lancer_interface()