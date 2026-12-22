
from logging.config import fileConfig

from alembic import context

from app.database.connection import (
    Base,
    engine,
    DATABASE_URL
)

# Import all models to register their metadata
import app.models


# Alembic configuration
config = context.config


# Configure Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# SQLAlchemy metadata
target_metadata = Base.metadata


# Offline migration configuration
def run_migrations_offline():

    url = DATABASE_URL.render_as_string(
        hide_password=False
    )

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
        compare_server_default=True
    )

    with context.begin_transaction():
        context.run_migrations()


# Online migration configuration
def run_migrations_online():

    with engine.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            compare_server_default=True
        )

        with context.begin_transaction():
            context.run_migrations()


# Execute migration
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
