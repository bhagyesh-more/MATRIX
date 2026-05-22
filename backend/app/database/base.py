from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Ensure all ORM models are imported so Alembic and metadata generation can discover them.
from app.roles import models as role_models  # noqa: F401
from app.permissions import models as permission_models  # noqa: F401
from app.users import models as user_models  # noqa: F401
from app.products import models as product_models  # noqa: F401
from app.blogs import models as blog_models  # noqa: F401
from app.careers import models as career_models  # noqa: F401
from app.applications import models as application_models  # noqa: F401
from app.notifications import models as notification_models  # noqa: F401
from app.analytics import models as analytics_models  # noqa: F401
