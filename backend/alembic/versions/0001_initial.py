from alembic import op
import sqlalchemy as sa
revision="0001_initial"
down_revision=None
branch_labels=None
depends_on=None
def upgrade():
    op.create_table("users",sa.Column("id",sa.Integer(),primary_key=True),sa.Column("login",sa.String(32),nullable=False),sa.Column("password_hash",sa.String(255),nullable=False),sa.Column("clearance",sa.String(20),nullable=False,server_default="internal"),sa.Column("created_at",sa.DateTime(timezone=True),nullable=False))
    op.create_index("ix_users_id","users",["id"])
    op.create_index("ix_users_login","users",["login"],unique=True)
    op.create_table("protected_resources",sa.Column("id",sa.Integer(),primary_key=True),sa.Column("name",sa.String(100),nullable=False),sa.Column("classification",sa.String(20),nullable=False),sa.Column("description",sa.Text(),nullable=False))
def downgrade():
    op.drop_table("protected_resources")
    op.drop_index("ix_users_login",table_name="users")
    op.drop_index("ix_users_id",table_name="users")
    op.drop_table("users")
